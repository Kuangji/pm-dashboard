"""Read-only comparison of two local 15 s review files. Python 3, ffprobe and ffmpeg.
Run with the path of the original 2026-12-15-coffee-sleeve directory.
This checks a particular edit, not video quality, rights, or audience response.
"""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys

def run(*args):
    return subprocess.check_output(args)

def read_one(path):
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)))
    v = next(x for x in info["streams"] if x["codec_type"] == "video")
    a = next(x for x in info["streams"] if x["codec_type"] == "audio")
    assert v["avg_frame_rate"] == "30/1" and v["r_frame_rate"] == "30/1"
    assert v["width"] == 1080 and v["height"] == 1920 and float(v["duration"]) == 15.
    assert int(a["sample_rate"]) == 48000 and a["channels"] == 2
    frames = run("ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-map", "0:v:0",
                 "-fps_mode", "passthrough", "-f", "framemd5", "-").decode()
    rows = [s.split(",") for s in frames.splitlines() if s and not s.startswith("#")]
    assert [int(row[2]) for row in rows] == list(range(450))
    return {"file": path.name, "sha256": sha256(path.read_bytes()).hexdigest(),
            "duration": 15, "fps": 30, "size": [v["width"], v["height"]]}, [r[-1].strip() for r in rows]

def subtitles(path):
    blocks = path.read_text(encoding="utf-8-sig").strip().split("\n\n")
    return [b.splitlines() for b in blocks]

def main(folder):
    source = folder / "A-astra"
    meta_a, a = read_one(source / "CozyFlow-Astra-15s.mp4")
    meta_b, b = read_one(source / "CozyFlow-Astra-NoNapkin-15s.mp4")
    sub_a = subtitles(folder / "cozyflow-15s.en.srt")
    sub_b = subtitles(source / "CozyFlow-Astra-NoNapkin-15s.en.srt")
    assert len(sub_a) == len(sub_b)
    changed_subs = [j+1 for j,(x,y) in enumerate(zip(sub_a,sub_b)) if x != y]
    changed = [j for j,(x,y) in enumerate(zip(a,b)) if x != y]
    boundaries = [0, 84, 156, 216, 324, 384, 450]
    shots = [{"shot": j+1, "start_s": u/30, "until_s": v/30, "all_frames": v-u,
              "changed_frames": sum(u <= f < v for f in changed)}
             for j, (u, v) in enumerate(zip(boundaries,boundaries[1:]))]
    result = {"inputs": [meta_a, meta_b], "picture_md5": "decoded frames, zero based",
              "shots": shots, "same_picture_frames": 450-len(changed), "different_picture_frames": len(changed),
              "changed_subtitle_cues": changed_subs,
              "only_expected_range_changed": changed == list(range(156,216)) and changed_subs == [3],
              "not_compared": ["audio equivalence", "truth", "ad suitability", "permissions", "cost"]}
    print(json.dumps(result, indent=2))
    return 0 if result["only_expected_range_changed"] else 1

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Provide the existing 2026-12-15-coffee-sleeve folder.")
    raise SystemExit(main(Path(sys.argv[1])))
