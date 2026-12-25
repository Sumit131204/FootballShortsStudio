"""YouTube GET adapters and Google desktop OAuth. Never log request bodies."""
import base64, ctypes, hashlib, json, os, secrets, time, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs,urlsplit,urlencode
from urllib.request import Request,HTTPRedirectHandler,build_opener
from urllib.error import HTTPError,URLError

HOME=Path(os.environ["LOCALAPPDATA"])/"FootballShortsStudio"
TOKEN=HOME/"oauth.dpapi"
CLIENT=Path("E:/FootyToonsSecrets/client_secret.json")
SCOPES=" ".join("https://www.googleapis.com/auth/"+s for s in ("youtube.readonly","yt-analytics.readonly"))
METRICS="views,engagedViews,likes,comments,shares,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost"
class Failure(Exception): pass

class Blob(ctypes.Structure):
    _fields_=[("size",ctypes.c_ulong),("data",ctypes.c_void_p)]

def protect(data,encrypt):
    buf=ctypes.create_string_buffer(data)
    src=Blob(len(data),ctypes.addressof(buf))
    dst=Blob()
    dll=ctypes.windll.crypt32
    fn=dll.CryptProtectData if encrypt else dll.CryptUnprotectData
    if not fn(ctypes.byref(src),None,None,None,None,1,ctypes.byref(dst)):
        raise Failure("Windows user vault unavailable")
    try:
        return ctypes.string_at(dst.data,dst.size)
    finally:
        ctypes.windll.kernel32.LocalFree(ctypes.c_void_p(dst.data))

def persist(record):
    HOME.mkdir(parents=True,exist_ok=True)
    temp=TOKEN.with_suffix(".tmp")
    temp.write_bytes(protect(json.dumps(record).encode(),True))
    temp.replace(TOKEN)

def load():
    if not TOKEN.exists():
        raise Failure("Connect first")
    return json.loads(protect(TOKEN.read_bytes(),False))

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def request(url,post=None,bearer=None):
    req=Request(url,urlencode(post).encode() if post else None,
                {"Authorization":"Bearer "+bearer} if bearer else {})
    for attempt in range(3):
        try:
            with build_opener(NoRedirect).open(req,timeout=25) as f:
                return {} if url.endswith("/revoke") else json.loads(f.read() or b"{}")
        except HTTPError as e:
            if e.code not in (429,500,502,503,504) or attempt==2:
                raise Failure("HTTP "+str(e.code)) from None
        except (URLError,OSError):
            if attempt==2:
                raise Failure("Network unavailable") from None
        time.sleep(2**attempt)

def exchange(rec,**params):
    try:
        token=request("https://oauth2.googleapis.com/token",dict(**rec["client"],**params))
    except Failure as e:
        if str(e)=="HTTP 400":
            raise Failure("Grant expired or revoked. Reconnect.") from None
        raise
    if set(SCOPES.split())!=set(token.get("scope",rec.get("scope","")).split()):
        raise Failure("Exactly both read scopes required")
    rec.update(token,expires=time.time()+token["expires_in"]-120)
    if not rec.get("refresh_token"):
        raise Failure("Offline authorization missing")
    persist(rec)

def connect():
    client=json.loads(CLIENT.read_text(encoding="utf-8-sig"))["installed"]
    if client.get("project_id")!="footytoons-studio":
        raise Failure("Check desktop client project")
    state=secrets.token_urlsafe()
    verifier=secrets.token_urlsafe(64)
    challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
    class Handler(BaseHTTPRequestHandler):
        timeout=5
        def log_message(self,*args): pass
        def do_GET(self):
            params=parse_qs(urlsplit(self.path).query)
            if params.get("state")!=[state]:
                self.send_error(400)
                return
            self.server.code=params.get("code",[None])[0]
            self.send_response(200)
            self.send_header("Content-Type","text/plain")
            self.send_header("Cache-Control","no-store")
            self.send_header("Referrer-Policy","no-referrer")
            self.end_headers()
            self.wfile.write(b"Return to the studio console to check authorization.")
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        redirect="http://127.0.0.1:%d/"%server.server_port
        url="https://accounts.google.com/o/oauth2/v2/auth?"+urlencode(dict(
            response_type="code",client_id=client["client_id"],redirect_uri=redirect,scope=SCOPES,
            access_type="offline",prompt="consent select_account",state=state,
            code_challenge=challenge,code_challenge_method="S256"))
        edge=Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")
        if edge.is_file():
            import subprocess
            subprocess.Popen([str(edge),"--new-window",url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        elif not webbrowser.open(url):
            raise Failure("Browser failed to open")
        print("Waiting for Google consent in the new window",flush=True)
        server.timeout=2
        end=time.time()+600
        while time.time()<end and not hasattr(server,"code"):
            server.handle_request()
        if not getattr(server,"code",None):
            raise Failure("Consent denied or timed out")
        exchange(dict(client={k:client[k] for k in ("client_id","client_secret")}),
                 grant_type="authorization_code",redirect_uri=redirect,code_verifier=verifier,code=server.code)

def disconnect():
    rec=load()
    request("https://oauth2.googleapis.com/revoke",dict(token=rec["refresh_token"]))
    TOKEN.unlink()

class API:
    def __init__(self):
        self.rec=load()
        if set(self.rec.get("scope","").split())!=set(SCOPES.split()):
            raise Failure("Reconnect with read-only permissions")
    def get(self,resource,**params):
        url=("https://youtubeanalytics.googleapis.com/v2/reports" if resource=="reports" else
             "https://www.googleapis.com/youtube/v3/"+resource)
        for attempt in range(2):
            if attempt or time.time()>=self.rec["expires"]:
                exchange(self.rec,grant_type="refresh_token",refresh_token=self.rec["refresh_token"])
            try:
                return request(url+"?"+urlencode(params),bearer=self.rec["access_token"])
            except Failure as e:
                if attempt or str(e)!="HTTP 401": raise
    def channel(self):
        items=self.get("channels",part="snippet,statistics,contentDetails",mine="true",
            fields="items(id,snippet(title),statistics,contentDetails(relatedPlaylists(uploads)))").get("items",[])
        if len(items)!=1: raise Failure("Select one channel")
        item=items[0]
        if item["snippet"]["title"].strip().casefold()!="footytoons":
            raise Failure("Wrong channel. Reconnect and select FootyToons.")
        stats=item.get("statistics",{})
        self.profile=dict(name="FootyToons",id=item["id"],views=stats.get("viewCount"),
            subscribers=None if stats.get("hiddenSubscriberCount") else stats.get("subscriberCount"),
            publishedVideos=stats.get("videoCount"))
        return item["id"],item["contentDetails"]["relatedPlaylists"]["uploads"]
    def pages(self,playlist):
        params=dict(part="contentDetails",playlistId=playlist,maxResults=50)
        while True:
            batch=self.get("playlistItems",**params)
            ids=[i["contentDetails"]["videoId"] for i in batch["items"]]
            if ids:
                yield self.get("videos",id=",".join(ids),part="snippet,contentDetails,statistics,status",
                    fields="items(id,snippet(channelId,title,publishedAt),contentDetails(duration),statistics,status(privacyStatus))")["items"]
            if not batch.get("nextPageToken"): break
            params["pageToken"]=batch["nextPageToken"]
    def report(self,vid,start,end,dimension="",metrics=METRICS):
        params=dict(ids="channel==MINE",startDate=start,endDate=end,filters="video=="+vid,metrics=metrics)
        if dimension: params["dimensions"]=dimension
        raw=self.get("reports",**params)
        return [dict(zip([h["name"] for h in raw["columnHeaders"]],row,strict=True))
                for row in raw.get("rows",[])]
    def comments(self,vid):
        data=self.get("commentThreads",part="snippet",videoId=vid,maxResults=100,
                      textFormat="plainText",fields="items(snippet/topLevelComment/snippet/textDisplay)")
        return [i["snippet"]["topLevelComment"]["snippet"]["textDisplay"] for i in data["items"]]

