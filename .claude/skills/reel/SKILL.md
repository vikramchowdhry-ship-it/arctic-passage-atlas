---
name: reel
description: Make a new Arctic Passage Atlas Instagram reel end to end - script, ElevenLabs narration, clips, build, checks. Use when asked for a new reel or to run the reel chain.
---

# Reel chain

The argument is the topic. With no topic, propose three that no earlier reel has covered
(`docs/social/REELS.md`, `docs/social/VOICEOVER_SCRIPTS.md`, `REELS` in `video/build_reels.py`).

New reels take the next free number (16 or later). Never rebuild an existing reel unless asked, and always pass
the number to `build_reels.py`: with no argument it rebuilds every reel. Posting is the user's job.

## 1. Script
- About 70 words, plain language, in the voice of the earlier reels. Check every fact against a source.
- Never call a ship-data gap suspicious or a dark vessel. Never call a changed pixel confirmed construction.
- Show the user the script and get a yes before spending anything.

## 2. Plan the pictures
- Reuse first: clips in `E:/atlas-reels/raw`, imagery in `video/assets`, screenshots in `E:/atlas-reels/shots`.
- Generate a new clip only when nothing banked fits. Use Higgsfield, price it first, and save it as
  `E:/atlas-reels/raw/reelNN_<name>.mp4`.

## 3. Narration (ElevenLabs connector)
- `creative_generate_speech`, model `eleven_multilingual_v2`, voice `Gfpl8Yo74Is0W6cPUWWT`
  (Max - Elearning and Documentary; the older notes only say "Max", so confirm by ear the first time),
  `model_parameters` `{"voice_settings": {"speed": 1.2}}`, `generations_count` 1.
- Speed 1.2 matters: the builder slows narration to 0.85.
- Run with `estimate_only` first (reel 11's script priced at about 224 credits).
- Ask once for both: the cost, and saving the MP3 as `E:/atlas-reels/raw/voiceNN.mp3`.

## 4. Build
1. Add the entry to `REELS` in `video/build_reels.py`. Generated footage keeps its "AI-generated footage" credit.
2. Add the script to `docs/social/VOICEOVER_SCRIPTS.md` and the Instagram caption to `docs/social/REELS.md`.
3. `python video/check_reel.py NN` and fix every PROBLEM.
4. `python video/build_reels.py NN`

## 5. Check before handing over
- Look at frames from the output: captions readable and spelled right, credits present, sign-off not cut off.
- Give the full path `E:/atlas-reels/out/arctic-passage-atlas-reel-NN.mp4`.
- Remind the user to turn on Instagram's AI label when uploading.
