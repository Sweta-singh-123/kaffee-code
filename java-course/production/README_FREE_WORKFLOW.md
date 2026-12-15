# Free workflow: AI clips you make by hand + the automatic assembly

No paid API, subscription or key is used anywhere. The old paid script is parked in `optional_paid/` and is not part of this workflow.
Project folder: `/Users/enfecsweta/Desktop/animation/java-course/production`

## Folders
```
production/
  episodes.py                 your story, dialogue, captions, outfits and timing (unchanged)
  dialogues.py                spoken lines (only used for the free voice fallback)
  PROMPTS_free_ep00-04.md     prompts to paste into the free AI video tools
  inbox/ep00/ ... ep04/       DROP your downloaded clips here (any file names)
  clips/ep00/ ...             s1.mp4, s2.mp4 ... (made automatically by ingest.py)
  out/ep00.mp4                the FINAL Reel, 1080x1920
  optional_paid/              the old Higgsfield API script (NOT used)
  backups/                    copies of the files before this change
../archive/blender_demo/      the old Blender stand-in files (archived, not deleted)
```

## Step by step (example: the Intro, ep00)
1. Open `PROMPTS_free_ep00-04.md`. In your free AI video tool choose **9:16**, the longest duration, highest resolution, audio ON if offered.
2. Make the Adam and Mia reference pictures first (prompts are in `../style_and_characters.md`, "Step 0") and upload them with every clip if the tool allows it.
3. Paste Clip 1's prompt, generate, download. Check the corners for a **watermark** and listen for audio.
4. Repeat for Clip 2 and Clip 3 (the Intro has 3 clips).
5. Save the three downloaded files in `/Users/enfecsweta/Desktop/animation/java-course/production/inbox/ep00/`.
6. In Terminal:
```
cd /Users/enfecsweta/Desktop/animation/java-course/production
../../demo/.venv/bin/python ingest.py ep00
../../demo/.venv/bin/python assemble.py --check ep00
../../demo/.venv/bin/python assemble.py ep00
open out/ep00.mp4
```
`ingest.py` copies the clips as s1.mp4, s2.mp4, s3.mp4 in the order they were downloaded. If the order is wrong use `ingest.py ep00 --order first.mp4,second.mp4,third.mp4`.

## What assemble.py does for you
- Keeps your story, captions and scene order. Adds captions, code cards and soft music. Exports 1080x1920.
- A clip shorter than planned: the last frame is held (up to 1.5 s). Longer: trimmed to the planned length (`--keep-length` turns this off).
- A clip that already has voices keeps them. A clip with no audio gets local voices from `dialogues.py`. These are **not** lip-synced, so clips with their own audio look better.
- Not 9:16: it is centre-cropped to 9:16. If a previous `out/ep00.mp4` exists it is moved to `out/_previous/`.

## Honest limits
- Free tools change their rules: check each tool's current terms, watermark and resolution yourself. I have not tested any of them.
- Faces may differ a little between clips. Redo a bad clip and run `ingest.py` again (the old clip is backed up in `clips/ep00/_backup_*`).
- This tool cannot detect a watermark. Look at every clip.
