"""Checks that a reel has every input before it is built. Reads files only: no ffmpeg run, no paid service.

    python video/check_reel.py 16 [more reel numbers...]
"""

from __future__ import annotations

import shutil
import sys

import build_reels as reels

FOLDERS = {"clip": reels.RAW, "video": reels.ASSETS, "still": reels.ASSETS, "shot": reels.SHOTS}


def check(number: int) -> tuple[list[str], list[str]]:
    """Return (problems that stop the build, warnings to read before building)."""
    spec = reels.REELS.get(number)
    if spec is None:
        return [f"no entry {number} in REELS in video/build_reels.py"], []

    problems: list[str] = []
    warnings: list[str] = []
    voice = next((p for p in (reels.RAW / f"voice{number}.wav", reels.RAW / f"voice{number}.mp3") if p.exists()), None)
    if voice is None:
        problems.append(f"missing narration: {reels.RAW / f'voice{number}.mp3'}")

    for kind, src, _text, _caption, credit in spec:
        if kind == "card":
            continue
        if not (FOLDERS[kind] / src).exists():
            problems.append(f"missing {kind}: {FOLDERS[kind] / src}")
        if kind == "clip" and not credit.startswith(reels.AI):
            problems.append(f"{src} is a generated clip without an '{reels.AI}' credit")

    if (reels.OUT / f"arctic-passage-atlas-reel-{number}.mp4").exists():
        warnings.append("this reel is already built; building again overwrites it")
    if problems:
        return problems, warnings

    # Same timing as build_reels.build(), so a long frozen frame shows up before rendering.
    speech = reels.duration(voice) / reels.VOICE_TEMPO
    outro = reels.RAW / "outro.mp3"
    if outro.exists():
        speech += 0.5 + reels.duration(outro) / reels.VOICE_TEMPO
    else:
        warnings.append("no outro.mp3, so the reel would have no sign-off")
    total = max(reels.TOTAL, speech + 1.0)
    words = [max(1, len(item[2].split())) for item in spec]
    for index, ((kind, src, *_), count) in enumerate(zip(spec, words), start=1):
        length = (total - 1.0) * count / sum(words) + (1.0 if index == len(spec) else 0.0)
        if kind in ("clip", "video"):
            stretch = 1.35 if kind == "clip" else 1.0
            held = length - reels.duration(FOLDERS[kind] / src) * stretch
            if held > 3:
                warnings.append(f"segment {index} freezes the last frame of {src} for {held:.1f}s")
    print(f"reel {number}: about {total:.1f}s")
    return problems, warnings


def main() -> int:
    numbers = [int(a) for a in sys.argv[1:]]
    if not numbers:
        print(__doc__)
        return 2
    missing = [tool for tool in ("ffmpeg", "ffprobe") if not shutil.which(tool)]
    if missing:
        print(f"not on PATH: {', '.join(missing)}")
        return 1
    failed = False
    for number in numbers:
        problems, warnings = check(number)
        for line in problems:
            print(f"reel {number}: PROBLEM {line}")
        for line in warnings:
            print(f"reel {number}: warning {line}")
        if not problems:
            print(f"reel {number}: ready")
        failed = failed or bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
