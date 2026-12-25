"""Frame-locked edits of existing studio files. All offsets are source seconds."""
import json
import subprocess
import numpy as np
from story_assets import require,save,workspace

BUSES="dialogue music ambience movement object comedy emotion transition".split()


def measure(path,target,peak):
    cmd=["ffmpeg","-hide_banner","-nostats","-i",path,"-vn","-af",
         f"loudnorm=I={target}:TP={peak}:LRA=9:print_format=json","-f","null","-"]
    log=subprocess.run(cmd,check=True,capture_output=True).stderr.decode(errors="replace")
    return json.loads(log[log.rindex("{"):log.rindex("}")+1])


def mix(plan,assets,folder,first,last,video,out,standards,final=False):
    opts=plan.get("mix",{})
    target=opts.get("lufs",standards["target_integrated_lufs"])
    cap=opts.get("peak",standards["max_true_peak_dbtp"])
    peak=cap-1.6
    duration=(last-first)/30
    args=["ffmpeg","-v","error","-y"]
    inputs=[]
    graph=[]
    names={b:[] for b in BUSES}
    cues=[]
    for cue in plan["audio"]:
        require(0<=cue["start"]<cue["end"]<=plan["frames"],"Audio outside picture")
        a,b=max(first,cue["start"]),min(last,cue["end"])
        if a>=b:
            continue
        bus=cue["bus"]
        idx=len(cues)
        cues.append(cue)
        offset=cue.get("offset",0)+(a-cue["start"])/30
        length=(b-a)/30
        inputs+=["-ss",str(offset),"-t",str(length),"-i",workspace(assets[cue["id"]])]
        fade=min(length/2,cue.get("fade",.025))
        graph.append(f"[{idx}:a]asetpts=PTS-STARTPTS,"
                     f"aresample=48000,aformat=channel_layouts=stereo,volume={cue.get('db',0)}dB,"
                     f"afade=in:d={fade},afade=out:st={length-fade}:d={fade},"
                     f"adelay={(a-first)*1600}S:all=1,apad=whole_len={(last-first)*1600}[c{idx}]")
        names[bus].append(f"[c{idx}]")
    streams=[]
    for bus,labels in names.items():
        if not labels:
            continue
        fx=f"volume={opts.get(bus,0)}dB"
        if bus=="music" and names["dialogue"]:
            # Sample-time gain with a short attack and longer release around spoken lines.
            env=[f"clip(min((t-{(c['start']-first)/30}+.08)/.08,({(c['end']-first)/30}+.24-t)/.24),0,1)"
                 for c in cues if c["bus"]=="dialogue"]
            fx+=",volume='1-0.65*min(1,"+"+".join(env)+")':eval=frame"
        graph.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0,{fx}[{bus}]")
        streams.append(f"[{bus}]")
    wave=folder/"premix.wav"
    if streams:
        tail="".join(streams)+f"amix=inputs={len(streams)}:normalize=0,atrim=end_sample={(last-first)*1600}"
        for a,b in plan.get("silence",[]):
            tail+=f",volume=0:enable='between(t,{(a-first)/30},{(b-first)/30})'"
        graph.append(tail+"[mix]")
        subprocess.run(args+inputs+["-filter_complex",";".join(graph),"-map","[mix]","-c:a","pcm_f32le",wave],check=True)
    else:
        subprocess.run(args+["-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t",str(duration),wave],check=True)
    m=measure(wave,target,peak)
    filters="anull"
    if streams:
        require(m["input_i"]!="-inf","Inactive audio cues")
        filters=(f"loudnorm=I={target}:TP={peak}:LRA=9:linear=true:measured_I={m['input_i']}:"
                 f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
                 f"offset={m['target_offset']},aresample=48000,alimiter=limit={10**(peak/20)}:level=0:latency=1")
    tmp=out.with_suffix(".partial.mp4")
    subprocess.run(args+["-i",video,"-i",wave,"-map","0:v","-map","1:a","-c:v","copy","-af",filters,
                         "-c:a","aac","-ar","48000","-ac","2","-b:a","192k","-movflags","+faststart",tmp],check=True)
    v,a=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",tmp]))["streams"]
    post=measure(tmp,target,peak)
    pcm=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",tmp,"-vn","-f","f32le","-"]),dtype="f")
    clipped=int(np.count_nonzero(abs(pcm)>=1))
    ok=((v["width"],v["height"])==((1080,1920) if final else (540,960)) and v["codec_name"]=="h264"
        and v["pix_fmt"]=="yuv420p" and v["r_frame_rate"]=="30/1" and int(v["nb_frames"])==last-first
        and a["sample_rate"]=="48000" and a["channels"]==2 and a["codec_name"]=="aac"
        and abs(float(a["duration"])-duration)<=1/30 and abs(float(a["start_time"])-float(v["start_time"]))<=1/30
        and not clipped and float(post["input_tp"])<=cap and (not streams or post["input_i"]!="-inf"))
    save(folder/"validation.json",dict(technical=ok,video=v,audio=a,clipped_samples=clipped,loudness=post,
                                      target=target,buses=names,first_frame=first,end_frame=last))
    require(ok,"Check validation.json before export")
    tmp.replace(out)



