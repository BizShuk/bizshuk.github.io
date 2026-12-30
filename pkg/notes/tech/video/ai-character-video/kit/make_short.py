#!/usr/bin/env python3
"""make_short.py - turn story.json into a finished short with MiniMax-H3 and ffmpeg.

Run inside the folder that holds story.json. Needs python3, ffmpeg, ffprobe.
Generation needs MINIMAX_API_KEY; plan, prompt, voice and cut work without it.

  plan                     check story.json and estimate the cost
  images                   generate missing reference images into refs/
  shoot  [shot ...]        generate takes until every shot has --takes of them
  prompt <shot>            print the final prompt and its reference files
  voice  <shot> <voice>    save the audio of a picked take as a voice reference
  cut                      edit the picked takes into short.mp4 and review.html

Add --draft to shoot, prompt, voice and cut to use the cheap draft profile.
"""
import argparse
import base64
import html
import json
import mimetypes
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API = os.environ.get("MINIMAX_API_BASE", "https://api.minimax.io")
POLL_SECONDS = float(os.environ.get("POLL_SECONDS", "10"))
FPS = 24
MAX_BODY = 64 * 1024 * 1024
MAX_IMAGES, MAX_VIDEOS, MAX_AUDIOS, MAX_FILES, MAX_PROMPT = 9, 3, 3, 12, 7000


def die(message):
    sys.exit(f"error: {message}")


def run(*args):
    done = subprocess.run([str(a) for a in args], capture_output=True, text=True)
    if done.returncode:
        die(f"{args[0]} failed\n{done.stderr[-1500:]}")
    return done.stdout


def probe(path):
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path))
    kinds = {s["codec_type"] for s in info["streams"]}
    return float(info["format"]["duration"]), "audio" in kinds


# --- API -------------------------------------------------------------------

def call(path, payload=None):
    key = os.environ.get("MINIMAX_API_KEY") or die("set MINIMAX_API_KEY first")
    body = json.dumps(payload).encode() if payload is not None else None
    if body and len(body) > MAX_BODY:
        die(f"request is {len(body) >> 20} MB, the limit is 64 MB: shrink the reference files")
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "make-short/1"}
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(API + path, body, headers), timeout=600) as res:
                return json.load(res)
        except urllib.error.HTTPError as err:
            detail = err.read().decode(errors="replace")
            if err.code != 429 or attempt == 4:
                die(f"HTTP {err.code} from {path}: {detail}")
            time.sleep(POLL_SECONDS * (attempt + 1))


def download(url, target):
    part = target.with_suffix(".part")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "make-short/1"}), timeout=600) as res:
        part.write_bytes(res.read())
    part.rename(target)


def data_uri(path):
    mime = {".wav": "audio/wav", ".mp3": "audio/mp3"}.get(path.suffix) or mimetypes.guess_type(path.name)[0]
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


# --- story -----------------------------------------------------------------

class Story:
    def __init__(self, draft):
        path = Path("story.json")
        if not path.exists():
            die("story.json not found in the current folder")
        self.data = json.loads(path.read_text())
        self.profile_name = "draft" if draft else "final"
        self.profile = self.data["video"][self.profile_name]
        self.images = {i["id"]: i for i in self.data["images"]}
        self.shots = {s["id"]: s for s in self.data["shots"]}
        self.takes_dir = Path("takes") / self.profile_name
        self.out_dir = Path("out") / self.profile_name
        self.check()

    def check(self):
        seen = []
        for image in self.images.values():
            for parent in image.get("from", []):
                if parent not in seen:
                    die(f"image {image['id']}: 'from' must name an earlier image, got {parent}")
            seen.append(image["id"])
        seen = []
        for shot in self.shots.values():
            name = shot["id"]
            for image in shot["images"]:
                if image not in self.images:
                    die(f"shot {name}: unknown image {image}")
            for voice in shot.get("voices", []):
                if voice not in self.data["voices"]:
                    die(f"shot {name}: unknown voice {voice}")
            if shot.get("start_from") and shot["start_from"] not in seen:
                die(f"shot {name}: start_from must name an earlier shot")
            if not 4 <= shot["seconds"] <= 15:
                die(f"shot {name}: seconds must be 4 to 15")
            seen.append(name)

    def shot(self, name):
        return self.shots.get(name) or die(f"unknown shot {name}; have {', '.join(self.shots)}")

    def image_file(self, name):
        return Path("refs") / f"{name}.jpg"

    def takes(self, name):
        found = [(int(re.fullmatch(rf"{re.escape(name)}_(\d+)", p.stem)[1]), p)
                 for p in self.takes_dir.glob(f"{name}_*.mp4") if re.fullmatch(rf"{re.escape(name)}_\d+", p.stem)]
        return dict(sorted(found))

    def picked(self, name):
        number = self.shot(name).get("pick", {}).get(self.profile_name, 1)
        return self.takes(name).get(number) or die(f"missing {self.takes_dir}/{name}_{number}.mp4")

    def last_frame(self, name):
        take = self.picked(name)
        target = self.takes_dir / f"{take.stem}_last.jpg"
        run("ffmpeg", "-v", "error", "-y", "-sseof", "-1", "-i", take, "-update", "1", "-q:v", "2", target)
        return target

    def request(self, shot):
        """Return (prompt, [(role, file)]) with labels numbered in upload order."""
        files, lines = [], []
        for name in shot["images"]:
            files.append(("reference_image", self.image_file(name)))
            lines.append(f"<Picture {len(files)}> shows {self.images[name]['shows']}.")
        if shot.get("start_from"):
            files.append(("reference_image", self.last_frame(shot["start_from"])))
            lines.append(f"<Picture {len(files)}> is the first frame of [Shot 1]. Continue from exactly this "
                         "pose, position, framing and light.")
        for index, motion in enumerate(shot.get("motions", []), 1):
            files.append(("reference_video", Path(motion["file"])))
            lines.append(f"<Video {index}> provides only {motion['provides']}. Do not copy its person, clothes or place.")
        audio = 0
        for name in shot.get("voices", []):
            voice = self.data["voices"][name]
            if Path(voice["file"]).exists():
                audio += 1
                files.append(("reference_audio", Path(voice["file"])))
                lines.append(f"<Audio {audio}> is the voice-timbre reference for {voice['speaker']}. "
                             "Use the timbre only, not its words.")
        count = lambda role: sum(r == role for r, _ in files)
        if count("reference_image") > MAX_IMAGES or count("reference_video") > MAX_VIDEOS \
                or count("reference_audio") > MAX_AUDIOS or len(files) > MAX_FILES:
            die(f"shot {shot['id']}: too many references")
        prompt = "\n".join([*lines, "", f"[Shot 1] {shot['prompt']}", "", f"Sound: {shot['sound']}", self.data["style"]])
        if len(prompt) > MAX_PROMPT:
            die(f"shot {shot['id']}: prompt is {len(prompt)} characters, the limit is {MAX_PROMPT}")
        return prompt, files

    def take_cost(self, shot):
        billed = shot["seconds"] + sum(probe(m["file"])[0] for m in shot.get("motions", []) if Path(m["file"]).exists())
        return billed * self.profile["usd_per_second"]


def confirm(cost, yes):
    if cost and not yes and input(f"This spends about ${cost:.2f}. Continue? [y/N] ").strip().lower() != "y":
        die("cancelled")


# --- commands --------------------------------------------------------------

def plan(story, _):
    prices = story.data["image"]
    image_cost = sum(prices["usd_edit"] if i.get("from") else prices["usd_new"] for i in story.images.values())
    seconds = sum(s["seconds"] for s in story.shots.values())
    print(f"{len(story.images)} reference images  ${image_cost:.2f}")
    print(f"{len(story.shots)} shots, {seconds} seconds")
    for name, profile in story.data["video"].items():
        print(f"  one take of every shot, {name:5} {profile['model']} {profile['resolution']}: "
              f"${seconds * profile['usd_per_second']:.2f}")


def images(story, args):
    prices = story.data["image"]
    todo = [i for i in story.images.values() if not story.image_file(i["id"]).exists()]
    confirm(sum(prices["usd_edit"] if i.get("from") else prices["usd_new"] for i in todo), args.yes)
    Path("refs").mkdir(exist_ok=True)
    for image in todo:
        payload = {"model": prices["model"], "prompt": image["prompt"], "size": image["size"],
                   "n": 1, "output_format": "jpeg", "response_format": "url"}
        path = "/v1/images/generations"
        if image.get("from"):
            path = "/v1/images/edits"
            payload["images"] = [{"image_url": data_uri(story.image_file(p))} for p in image["from"]]
        item = call(path, payload)["data"][0]
        if "error" in item:
            die(f"image {image['id']}: {item['error']['message']}")
        download(item["url"], story.image_file(image["id"]))
        print(f"refs/{image['id']}.jpg")


def wait_for(ticket):
    """Poll a saved task and download it. A rerun resumes here instead of paying again."""
    task_id = json.loads(ticket.read_text())["task_id"]
    while True:
        task = call(f"/v2/query/video_generation/{task_id}")["task"]
        if task["status"] == "succeeded":
            download(task["content"]["url"], ticket.with_suffix(".mp4"))
            return
        if task["status"] in ("failed", "cancelled"):
            ticket.rename(ticket.with_suffix(".failed"))
            die(f"{ticket.stem} {task['status']}: {task.get('error')}")
        time.sleep(POLL_SECONDS)


def shoot(story, args):
    shots = [story.shot(n) for n in args.names] or list(story.shots.values())
    story.takes_dir.mkdir(parents=True, exist_ok=True)
    tickets = lambda s: [p for p in story.takes_dir.glob(f"{s['id']}_*.json") if not p.with_suffix(".mp4").exists()]
    missing = lambda s: max(0, args.takes - len(story.takes(s["id"])) - len(tickets(s)))
    confirm(sum(missing(s) * story.take_cost(s) for s in shots), args.yes)
    for shot in shots:
        count = missing(shot)
        if count:
            prompt, files = story.request(shot)
            for _, file in files:
                if not file.exists():
                    die(f"shot {shot['id']}: missing {file}")
            content = [{"type": "text", "text": prompt}]
            for role, file in files:
                kind = {"reference_image": "image_url", "reference_video": "video_url", "reference_audio": "audio_url"}[role]
                content.append({"type": kind, kind: {"url": data_uri(file)}, "role": role})
            used = [int(p.stem.rsplit("_", 1)[1]) for p in story.takes_dir.glob(f"{shot['id']}_*.json")]
            first = max([0, *story.takes(shot["id"]), *used]) + 1
            for number in range(first, first + count):
                task = call("/v2/video_generation", {
                    "model": story.profile["model"], "resolution": story.profile["resolution"],
                    "ratio": story.data["video_ratio"], "duration": shot["seconds"], "content": content})
                ticket = story.takes_dir / f"{shot['id']}_{number}.json"
                ticket.write_text(json.dumps({"task_id": task["task_id"], "prompt": prompt}, ensure_ascii=False, indent=1))
        for ticket in sorted(tickets(shot)):
            wait_for(ticket)
            print(ticket.with_suffix(".mp4"))


def prompt(story, args):
    text, files = story.request(story.shot(args.names[0] if args.names else die("name a shot")))
    print(text, "\n\nReference files, in upload order:")
    for role, file in files:
        print(f"  {role:16} {file}")


def voice(story, args):
    if len(args.names) != 2 or args.names[1] not in story.data["voices"]:
        die("usage: voice <shot> <voice name from story.json>")
    target = Path(story.data["voices"][args.names[1]]["file"])
    target.parent.mkdir(exist_ok=True)
    take = story.picked(args.names[0])
    if not probe(take)[1]:
        die(f"{take} has no audio")
    run("ffmpeg", "-v", "error", "-y", "-i", take, "-vn", "-t", "15", "-ac", "1", "-ar", "32000", target)
    print(target)


def cut(story, _):
    size = story.data["output"]
    story.out_dir.mkdir(parents=True, exist_ok=True)
    inputs, graph, total = [], [], 0.0
    for index, shot in enumerate(story.shots.values()):
        take = story.picked(shot["id"])
        length, has_audio = probe(take)
        # A chained take repeats the previous last frame, so drop one frame.
        skip = 1 / FPS if shot.get("start_from") else 0
        frames = int((length - skip) * FPS + 0.01)
        length = frames / FPS
        inputs += ["-ss", f"{skip:.5f}", "-i", take]
        graph.append(f"[{index}:v]fps={FPS},scale={size['width']}:{size['height']}:force_original_aspect_ratio=increase,"
                     f"crop={size['width']}:{size['height']},setsar=1,trim=end_frame={frames},setpts=PTS-STARTPTS[v{index}]")
        source = f"[{index}:a]" if has_audio else "anullsrc=r=48000:cl=stereo,"
        graph.append(f"{source}aresample=48000,aformat=channel_layouts=stereo,apad,atrim=end={length:.5f},"
                     f"asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={length - 0.02:.5f}:d=0.02[a{index}]")
        total += length
    count = len(story.shots)
    graph.append("".join(f"[v{i}][a{i}]" for i in range(count)) + f"concat=n={count}:v=1:a=1[v][mix]")
    music = Path(story.data.get("music") or "-")
    if music.exists():
        # The shot audio pushes the music down while somebody speaks.
        inputs += ["-stream_loop", "-1", "-i", music]
        graph.append(f"[mix]asplit[main][key];[{count}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.35[bgm];"
                     "[bgm][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[low];"
                     "[main][low]amix=inputs=2:duration=first:normalize=0[mix2]")
    last = "[mix2]" if music.exists() else "[mix]"
    graph.append(f"{last}loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    target = story.out_dir / "short.mp4"
    run("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(graph), "-map", "[v]", "-map", "[a]",
        "-t", f"{total:.5f}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", target)
    review(story)
    print(f"{target}  {probe(target)[0]:.2f}s\n{story.out_dir / 'review.html'}")


def review(story):
    """One row per shot: references, then first, middle and last frame of the picked take."""
    frames = story.out_dir / "frames"
    frames.mkdir(exist_ok=True)
    rows = []
    for shot in story.shots.values():
        take = story.picked(shot["id"])
        cells = [(name, Path("../..") / story.image_file(name)) for name in shot["images"]]
        for label, seek in (("first", ["-ss", "0"]), ("middle", ["-ss", f"{probe(take)[0] / 2:.3f}"]), ("last", ["-sseof", "-1"])):
            shotfile = frames / f"{take.stem}_{label}.jpg"
            only = ["-update", "1"] if label == "last" else ["-frames:v", "1"]
            run("ffmpeg", "-v", "error", "-y", *seek, "-i", take, *only, "-q:v", "3", shotfile)
            cells.append((label, Path("frames") / shotfile.name))
        rows.append(f"<h2>{html.escape(take.name)}</h2><div>" + "".join(
            f'<figure><img src="{html.escape(str(src))}"><figcaption>{html.escape(name)}</figcaption></figure>'
            for name, src in cells) + "</div>")
    (story.out_dir / "review.html").write_text(
        '<!DOCTYPE html><meta charset="UTF-8"><title>review</title><style>body{font:14px sans-serif;margin:24px}'
        "div{display:flex;gap:8px;overflow-x:auto}figure{margin:0}img{height:130px}</style>"
        '<video src="short.mp4" controls height="360"></video>' + "".join(rows))


def main():
    commands = {f.__name__: f for f in (plan, images, shoot, prompt, voice, cut)}
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=commands)
    parser.add_argument("names", nargs="*")
    parser.add_argument("--draft", action="store_true", help="use the cheap draft profile")
    parser.add_argument("--takes", type=int, default=1, help="takes to have per shot (default 1)")
    parser.add_argument("--yes", action="store_true", help="skip the cost question")
    args = parser.parse_args()
    commands[args.command](Story(args.draft), args)


if __name__ == "__main__":
    main()
