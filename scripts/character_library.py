"""Local character lookup, atlas alignment and verified registration. Paths are studio-relative."""
import reference_guide
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import unicodedata

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "assets/characters"
INDEX = LIB / "asset_manifest.json"
REGISTRY = LIB / "CHARACTER_REGISTRY.md"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as temp:
        temp.write(text)
    try:
        os.replace(temp.name, path)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def save(path, data):
    atomic(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def key(name):
    folded = unicodedata.normalize("NFKD", name.casefold())
    return "".join(c for c in folded if c.isalnum())


def eligible(entry):
    return (entry.get("design_standard") == "reference-first"
            and entry.get("status") == "approved")


def lookup(name):
    from character_vault import Store
    from character_reuse import approved
    s=Store(ROOT)
    p=s.find(name)
    if not p:return []
    return [dict(character_id=p['id'],character_name=p['full_name'],master=path,appearance_period=a.get('period'),version=a['version']) for path,(_,a) in approved(s).items() if a['id']==p['active_master']]

def historical_lookup(name):
    matches = []
    for entry in read(INDEX)["characters"]:
        if not eligible(entry):
            continue
        identity = read(ROOT / entry["identity"])
        aliases = [entry["id"], identity["character_name"], *identity.get("aliases", [])]
        if key(name) in map(key, aliases):
            matches.append(identity)
    return matches


def workspace(path):
    result = (ROOT / path).resolve()
    if not result.is_relative_to(ROOT):
        raise ValueError("Outside the workspace")
    return result


def requirements(plan):
    """Resolve a shot list into reusable assets and work for the agent."""
    library = read(INDEX)
    from character_vault import Store
    from character_reuse import requests,approved
    vault=Store(ROOT)
    report=vault.plan(list(requests(plan)))
    eligible_files=approved(vault)
    pending = {}
    cursor = 0
    for shot in plan["scenes"]:
        start = round(shot["start_sec"] * plan["fps"])
        stop = round(shot["end_sec"] * plan["fps"])
        if start != cursor or stop <= start:
            raise ValueError(f"Check timing at {shot['scene_id']}")
        cursor = stop
        for actor in shot["characters"]:
            name = actor["name"]
            matches = lookup(name)
            item = pending.setdefault(name, {"research": [], "matches": [], "missing": {}})
            item["reference_study"] = reference_guide.character(name)
            item["matches"] = [m["character_id"] for m in matches]

            for field in ("action_sequence","expression_sequence"):
                times = [row[0] for row in actor[field]]
                if not times or times[0] != start or times != sorted(set(times)) or times[-1] >= stop:
                    raise ValueError(f"Check {field} in {shot['scene_id']} for {name}")
            choices=[row for row in report['rows'] if row['request']['name']==name and row['request']['scene']==shot['scene_id']]
            item['reuse']=[row for row in report['rows'] if row['request']['name']==name]
            item['research']=list(dict.fromkeys(q['query'] for row in item['reuse'] for q in row['research']))
            allowed={row['path'] for row in choices if row['action']=='REUSE_EXISTING' and row['path'] in eligible_files}
            for path in actor["reusable_assets"]:
                if path not in allowed:
                    raise ValueError("Unapproved character asset: " + path)
                if not workspace(path).is_file():
                    raise FileNotFoundError(path)
            for request in actor["generation_prompts"]:
                if actor.get("master") in library["legacy_art_sha256"]:
                    item["missing"][request["path"]] = {"next": "replan", "prompt": "Fresh reference-first ID and brief required"}
                    continue
                item["missing"][request["path"]] = {
                    "next": "inspect" if workspace(request["path"]).is_file() else "consult reuse decisions",
                    "prompt": request["prompt"]
                }
    return {"reuse_report": report, "cast": pending, "frames": cursor, "blockers": plan.get("blocking_assets", [])}


def align(spec):
    """Place intact cells. Use a stable socket and a span calibrated for this view."""
    # Reject face cleanup instructions, including per-cell requests. The preview
    # is disposable. Only the complete original cell supplies production pixels.
    for options in (spec, *spec["cells"]):
        for name in ("mirror", "flip", "symmetrize", "normalize_face", "level_eyes",
                     "smooth_contours", "warp", "cleanup"):
            if options.get(name):
                raise ValueError(f"Preserve intentional drawing asymmetry: {name}")
    image = Image.open(workspace(spec["source"])).convert("RGBA")
    folder = workspace(spec["output"])
    folder.mkdir(parents=True, exist_ok=True)
    w, h = spec["canvas"]
    thumb = Image.new("RGB", (720, 268 * ((len(spec["cells"]) + 2) // 3)), "#c0dadb")
    pen = ImageDraw.Draw(thumb)
    for i, cell in enumerate(spec["cells"]):
        name = cell["id"]
        if not re.fullmatch("[a-z0-9_]+", name):
            raise ValueError(name)
        left, top, right, bottom = cell["crop"]
        if not (0 <= left < right <= image.width and 0 <= top < bottom <= image.height):
            raise ValueError(f"Invalid crop for {name}")
        tile = image.crop(cell["crop"])
        alpha = tile.getchannel("A")
        ink = alpha.point(lambda a: 255 if a > 90 else 0).getbbox()
        if not ink or ink == (0, 0, tile.width, tile.height):
            raise ValueError(f"Check transparency for {name}")
        factor = spec["target_span"] / cell["span"]
        x, y = cell["anchor"]
        dx = round(spec["anchor"][0] - (x-left)*factor)
        dy = round(spec["anchor"][1] - (y-top)*factor)
        if min(dx+ink[0]*factor, dy+ink[1]*factor, w-dx-ink[2]*factor, h-dy-ink[3]*factor) < 0:
            raise ValueError(f"Clipped sprite {name}")
        if factor <= 0:
            raise ValueError(f"Invalid uniform scale for {name}")
        scaled = tile if factor == 1 else tile.resize(
            (round(tile.width*factor), round(tile.height*factor)), Image.Resampling.LANCZOS)
        out = Image.new("RGBA", (w, h))
        out.alpha_composite(scaled, (dx,dy))
        destination = folder / (name + ".png")
        if destination.exists():
            if Image.open(destination).convert("RGBA").tobytes() != out.tobytes():
                raise ValueError(f"Choose a new version path for {destination}")
        else:
            out.save(destination)
        out.thumbnail((226,236))
        col, row = (i%3)*240, (i//3)*268
        thumb.paste(out, (col+(240-out.width)//2,row+5), out)
        pen.text((col+10,row+244), name, fill="#17172b")
    preview = workspace(spec["contact_sheet"])
    preview.parent.mkdir(parents=True, exist_ok=True)
    thumb.save(preview)


def describe(path):
    with Image.open(path) as im:
        im.load()
        return dict(path=path.relative_to(ROOT).as_posix(), size=im.size, mode=im.mode,
                    sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def register(spec):
    if 'kind' in spec:
        from character_vault import Store
        vault=Store(ROOT)
        result=vault.ingest(spec)
        vault.publish()
        return result
    # Previous registration specs must never update historical files.
    if not spec.get("master"):
        raise ValueError("Historical recording registration retired. Supply a V3 ingest record.")
    if describe(workspace(spec["master"]))["sha256"] in read(INDEX)["legacy_art_sha256"].values():
        raise ValueError("Legacy artwork excluded")
    raise ValueError("Use character_vault.py ingest and review. Historical writes disabled.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["lookup","align","register","plan"])
    parser.add_argument("value", help="Name or JSON file")
    args = parser.parse_args()
    if args.command == "lookup":
        from character_vault import Store
        print(json.dumps(Store(ROOT).find(args.value), ensure_ascii=True, indent=2))
    else:
        spec = read(workspace(args.value))
        if args.command == "plan":
            print(json.dumps(requirements(spec), ensure_ascii=True, indent=2))
        elif args.command == "align":
            align(spec)
        else:
            register(spec)
