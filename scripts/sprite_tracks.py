"""Discrete HyperFrames sprite tracks. Input times are absolute video frames."""
from base64 import b64encode
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def track(events, files, frame_count, fps, rules, style, opaque=False):
    """Switch exactly one complete sprite on each boundary, with no opacity interpolation."""
    if not events or events[0][0] != 0:
        raise ValueError("Sprite tracks start at zero")
    times = [frame for frame, _ in events]
    if times != sorted(set(times)) or times[-1] >= frame_count:
        raise ValueError("Out of order sprite frames")
    tags = []
    size = None
    for sprite in dict.fromkeys(name for _, name in events):
        path = (ROOT / files[sprite]).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError(path)
        with Image.open(path) as image:
            if (image.mode != "RGBA" and not opaque) or (size and size != image.size):
                raise ValueError(f"Unaligned sprite {path}")
            size = image.size
        animation = "sprite" + str(len(rules))
        states = []
        for frame, name in events:
            at = max(0, (frame - .001) * 100 / frame_count)
            states.append(f"{at:.7f}%{{opacity:{int(name == sprite)}}}")
        states.append(f"100%{{opacity:{int(events[-1][1] == sprite)}}}")
        rules.append("@keyframes " + animation + "{" + "".join(states) + "}")
        data = b64encode(path.read_bytes()).decode()
        mime = Image.MIME[image.format]
        tags.append(f'<img alt="" style="position:absolute;{style};animation:{animation} {frame_count/fps}s steps(1,end) both" src="data:{mime};base64,{data}">')
    return "".join(tags)
