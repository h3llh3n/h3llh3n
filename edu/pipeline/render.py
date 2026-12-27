"""Step 4. Manim 으로 장면마다 mp4 를 만든다. 내용이 바뀌지 않은 장면은 다시 만들지 않는다."""
import importlib.util
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .common import BUILD, FONT, FPS, ROOT, VIDEO, load, save, sha, stop

OUT = BUILD / "scenes"
STAGE = ROOT / "stages" / f"{VIDEO}.py"


def key(s):
    code = b"".join((Path(__file__).parent / n).read_bytes() for n in ("stage.py", "props.py")) + STAGE.read_bytes()
    return sha(code + FONT.read_bytes() + json.dumps([s, FPS], ensure_ascii=False, sort_keys=True).encode())[:16]


def video_class():
    spec = importlib.util.spec_from_file_location("edu_stage", STAGE)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.Video


def one(i):
    """하위 프로세스에서 장면 하나를 만든다."""
    from manim import tempconfig
    Stage = video_class()
    s = load("scenes.json")[i]
    Stage.data = s
    low = os.environ.get("EDU_PREVIEW")
    with tempconfig({"pixel_width": 640 if low else 1920, "pixel_height": 360 if low else 1080, "frame_rate": FPS, "media_dir": str(BUILD / "media" / s["scene_id"]),
                     "output_file": s["scene_id"], "disable_caching": True, "progress_bar": "none", "verbosity": "ERROR"}):
        sc = Stage()
        sc.render()
        Path(sc.renderer.file_writer.movie_file_path).replace(OUT / f"{s['scene_id']}.mp4")


def length(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout.strip().strip(","))


def run():
    scenes = load("scenes.json")
    OUT.mkdir(parents=True, exist_ok=True)
    only = os.environ.get("EDU_ONLY", "").split(",") if os.environ.get("EDU_ONLY") else None
    done = load("render.json") if (BUILD / "render.json").exists() else {}
    todo = [i for i, s in enumerate(scenes) if (not only or s["scene_id"] in only)
            and (done.get(s["scene_id"], {}).get("key") != key(s) or not (OUT / f"{s['scene_id']}.mp4").exists())]

    def go(i):
        r = subprocess.run([sys.executable, "-W", "ignore", "-m", "edu.pipeline.render", str(i)], capture_output=True, text=True)
        return i, r.returncode, r.stderr[-1800:]
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        errors = [f"{scenes[i]['scene_id']}: {e}" for i, c, e in pool.map(go, todo) if c]
    for i in todo:
        s = scenes[i]
        p = OUT / f"{s['scene_id']}.mp4"
        if p.exists() and not any(e.startswith(s["scene_id"]) for e in errors):
            d = length(p)
            done[s["scene_id"]] = {"key": key(s), "seconds": round(d, 3)}
            if abs(d - s["duration_sec"]) > .1:
                errors.append(f"{s['scene_id']}: 길이 {d:.2f}초, 계획 {s['duration_sec']:.2f}초")
    if not os.environ.get("EDU_PREVIEW"):
        save("render.json", done)
    stop(errors, "4 렌더")
    return f"{len(todo)}장면 새로 만듦, 전체 {len(scenes)}장면"


if __name__ == "__main__":
    one(int(sys.argv[1]))
