#!/usr/bin/env python3
"""train_lora.py - pack takes into a dataset, train a MiniMax-H3 LoRA on fal, compare it.

Run inside the folder that holds the LoRA story.json, with make_short.py one folder up.
Needs ffmpeg. train and compare also need `pip install fal-client` and FAL_KEY.

  pack                 picked takes + captions -> dataset/ and dataset.zip
  train   --steps N    train, then save the LoRA and the clips fal really used into loras/
  compare --steps N    render each test prompt without and with the LoRA, side by side

train and compare can be stopped and run again: finished work is not paid for twice.
"""
import argparse
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from make_short import Story, confirm, die, download, probe, run  # noqa: E402

TRAINER, USD_PER_STEP = "minimax/h3/t2v/trainer", 0.005
VIDEO, USD_PER_SECOND, SECONDS = "minimax/h3/text-to-video/lora", 0.075, 5
WIDTH, HEIGHT, FPS, MIN_CLIPS, MIN_STEPS = 1280, 704, 24, 10, 100
DATASET, ARCHIVE, LORAS, COMPARE = Path("dataset"), Path("dataset.zip"), Path("loras"), Path("compare")


def fal():
    try:
        import fal_client
    except ImportError:
        die("run: pip install fal-client")
    return fal_client


def job(ticket, app, arguments):
    """Submit once and remember the request, so a second run waits for it instead of paying again."""
    client = fal()
    from httpx import TransportError  # installed with fal-client
    try:
        if not ticket.exists():
            ticket.write_text(json.dumps({"request_id": client.submit(app, arguments=arguments()).request_id}))
        return client.result(app, json.loads(ticket.read_text())["request_id"])
    except client.FalClientHTTPError as err:
        hint = f"If the job itself failed, delete {ticket} and run again." if ticket.exists() else "fal refused the request."
        die(f"{err}\n{hint}")
    except TransportError as err:
        die(f"connection problem: {err}\n" + ("Run the same command again to keep waiting." if ticket.exists()
            else "Check fal.ai/dashboard for the job before running again."))


def pack(story, _):
    shots = story.shots.values()
    if len(shots) < MIN_CLIPS:
        die(f"{len(shots)} clips, need at least {MIN_CLIPS}")
    DATASET.mkdir(exist_ok=True)
    for old in DATASET.iterdir():
        old.unlink()
    for shot in shots:
        take = story.picked(shot["id"])
        if not probe(take)[1]:
            die(f"{take} has no sound; H3 learns picture and sound together")
        run("ffmpeg", "-v", "error", "-y", "-i", take,
            "-vf", f"fps={FPS},scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,crop={WIDTH}:{HEIGHT}",
            "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", DATASET / f"{shot['id']}.mp4")
        (DATASET / f"{shot['id']}.txt").write_text(f"{story.data['trigger']}, {shot['caption']}\n")
    with zipfile.ZipFile(ARCHIVE, "w") as archive:
        for file in sorted(DATASET.iterdir()):
            archive.write(file, file.name)
    print(f"{ARCHIVE}: {len(shots)} clips. 30 passes over them is {len(shots) * 30} steps")


def train(story, args):
    if not ARCHIVE.exists():
        die("run pack first")
    if args.steps < MIN_STEPS:
        die(f"fal bills at least {MIN_STEPS} steps")
    name = f"{story.data['trigger']}_{args.steps}"
    lora, ticket = LORAS / f"{name}.safetensors", LORAS / f"{name}.json"
    if lora.exists():
        die(f"{lora} exists; delete it and {ticket.name} to train again")
    if not ticket.exists():
        confirm(args.steps * USD_PER_STEP, args.yes)
    LORAS.mkdir(exist_ok=True)
    result = job(ticket, TRAINER, lambda: {
        "training_data_url": fal().upload_file(str(ARCHIVE)), "number_of_steps": args.steps,
        "rank": 16, "learning_rate": 2e-4, "strict_dataset": True, "debug_dataset": True})
    if result.get("debug_dataset"):
        download(result["debug_dataset"]["url"], LORAS / f"{name}_dataset.zip")
    download(result["lora_file"]["url"], lora)
    print(lora)


def compare(story, args):
    lora = LORAS / f"{story.data['trigger']}_{args.steps}.safetensors"
    if not lora.exists():
        die(f"missing {lora}; run train --steps {args.steps}")
    COMPARE.mkdir(exist_ok=True)
    todo = [(number, prompt, scale, COMPARE / f"{args.steps}_{number}_{'on' if scale else 'off'}.mp4")
            for number, prompt in enumerate(story.data["tests"], 1) for scale in (0, 1)]
    todo = [t for t in todo if not t[3].exists()]
    confirm(sum(not t[3].with_suffix(".json").exists() for t in todo) * SECONDS * USD_PER_SECOND, args.yes)
    url = fal().upload_file(str(lora)) if todo else None
    for number, prompt, scale, target in todo:
        result = job(target.with_suffix(".json"), VIDEO, lambda: {
            "prompt": f"{story.data['trigger']}, {prompt}", "duration": SECONDS, "resolution": "768P",
            "aspect_ratio": "16:9", "seed": 7, "prompt_expansion_mode": "disabled",
            "loras": [{"path": url, "scale": scale}]})
        download(result["video"]["url"], target)
    for number in range(1, len(story.data["tests"]) + 1):
        off, on = (COMPARE / f"{args.steps}_{number}_{side}.mp4" for side in ("off", "on"))
        both = COMPARE / f"{args.steps}_{number}.mp4"
        run("ffmpeg", "-v", "error", "-y", "-i", off, "-i", on, "-filter_complex", "[0:v][1:v]hstack[v]",
            "-map", "[v]", "-map", "1:a?", "-pix_fmt", "yuv420p", both)
        print(f"{both}  left: without LoRA, right: with LoRA")


def main():
    commands = {f.__name__: f for f in (pack, train, compare)}
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=commands)
    parser.add_argument("--steps", type=int, default=400, help="training steps (default 400)")
    parser.add_argument("--yes", action="store_true", help="skip the cost question")
    args = parser.parse_args()
    commands[args.command](Story(draft=False), args)


if __name__ == "__main__":
    main()
