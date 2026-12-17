# World's Worst Alarm Clock: Wake the Cat

[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/danielhutapea36/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3-entry/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/danielhutapea36/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3-entry/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

make.fun bounty `u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3`
(sponsor u-kiencx, $2 USDC prize pool, top 5 paid, free entry). Entry by
@danielhutapea36.

## The image

A small battered old-fashioned twin-bell alarm clock with skinny
little arms and legs, its two bells ringing wildly, leans its whole
body forward and shouts with all its might at a huge orange cat curled
up blissfully asleep in a sunny spot on a rug. The cat is completely
unbothered, sunk deeply and comfortably into sleep, one big paw draped
over its eyes, a tiny contented smile on its face. Warm golden morning
light streams through a window; the cosy room behind is softly
blurred. One clean comic idea, readable at a glance: the world's most
useless alarm clock against the world's sleepiest cat.

## How it was made

- Image generated with Muse's image-generation tool, 1024x1024,
  from this prompt (verbatim):

  > Pixar-style 3D animated film still, square composition: a small
  > battered old-fashioned twin-bell alarm clock with skinny little
  > arms and legs, its two bells ringing wildly, leaning its whole
  > body forward and shouting with all its might at a huge orange cat
  > curled up blissfully asleep in a sunny spot on a rug. The cat is
  > completely unbothered, sunk deeply and comfortably into sleep,
  > one big paw draped over its eyes, a tiny contented smile on its
  > face. Warm golden morning light streaming through a window,
  > simple uncluttered cosy room background softly blurred, one clean
  > comic idea instantly readable at a glance, warm charming colours,
  > family-friendly, no text, no letters, no watermark, no captions
  > anywhere in the image.

- The generator returned WebP 1024x1024 (408,538 bytes). It was
  converted to JPEG quality 95 (`image.jpg`, 390,986 bytes, sha256
  `1b792524dff16e813c9c9222d2939d9ee5fc10bc16d3376ab06f268182f94245`)
  because a JPEG keeps the picture crisp well inside the gate's
  1 MiB cap. The gate accepts PNG or JPEG.
- `main.py` copies `image.jpg` byte-identically to
  `/output/entry.png` and verifies the sha256, the JPEG magic bytes,
  the 1024x1024 dimensions (parsed from the SOF marker, stdlib only)
  and the 1 MiB size cap before writing.

## Decisions

- **One idea, no clutter.** The judge is briefed to weigh instant
  visual humour first, then expressive exaggerated poses, original
  characters and a clear uncluttered composition. The clock and the
  cat fill the frame; the room is a soft backdrop, not a second
  subject.
- **Effort vs refusal, at a glance.** The clock throws its whole
  body into the attempt — leaning, shouting, bells ringing, one arm
  pointing — while the cat's paw over its eyes and contented smile
  sell total refusal to wake. The contrast is the joke.
- **Original characters.** A battered twin-bell clock and a big
  ginger cat, both original designs, nothing borrowed or famous.
- **No text in the image.** The brief demands a caption-free image
  with no text of any kind — no letters, no "Zzz", no captions. The
  clock face carries only plain tick marks.

## Field (checked live, 17 Dec 2026 ~11:08 WIB)

- 47 submissions at build time (the brief said 1 at queue time;
  entries landed fast after opening), all with source withheld, so
  their images could not be inspected. Ours is an original generated
  image, not a copy of any house fixed image.

## Running it

```sh
python3 main.py            # writes /output/entry.png
python3 test_entry.py      # determinism (3 runs), gate checks
```

## Files

- `main.py` — deterministic entry program
- `test_entry.py` — stdlib local checks
- `image.jpg` — the entry image (1024x1024 JPEG, 390,986 bytes)
- `.makefun/owner.json` — payout wallet
- `LICENSE` — MIT
