# Review

## Before the preview: `check`
| It says | Do |
|---|---|
| ... stands in ... | body or leg in a wall, step or tree: move the mob, or the block. Hands and small overlaps it can't judge: look |
| drifts ... degrees over ... s | repeat the pose just before the next move |
| no mob in the middle of this shot | aim again, unless the shot is of a thing |
| sounds together reach | lower one of them |
| camera is inside / under the ground | move it |
| one shot of ... s without a cut | cut to a reaction |
| the film runs on to frame ... | some hidden key lies far behind the end: move it, or you render minutes of nothing |

## In the preview
Ask for the frames that can go wrong, not evenly spaced ones: contacts, doorways, the first and last frame of every shot, **the very last frame of the film** (a set that is hidden "at the end" is gone there), the highest point of a jump.
1. **Feet** on the ground? Look low along the floor.
2. **Heads, hands and arms** out of walls, doors and each other? Seen from the mob's front, do two arms that reach for something run side by side, not crossed?
3. **Sizes** right next to a door and next to each other?
4. **Blocks**: every tree, post and house in the background on the ground (daylight, full size), logs upright, stairs the right way round, nothing flickering, no hole where a wall should end? A thin dotted line along a row of blocks comes from a still camera, not from the land: move it up or down by .1 to .3 units.
5. **Behind the windows**: landscape, houses, trees? A flat green line there makes the whole set look unfinished.
6. **Is the joke in the picture**, large and in the light, without anything in front of it?
7. **Left behind**: smoke from the shot before, a hidden thing floating in, a pose from the last beat?
8. **Text** spelt right, not mirrored, long enough to read (1 s for 2 words)?
9. **Pictures and signs**: centered on their board, the same edge on all four sides, nothing older showing from under them?
10. Does the cut keep left and right?

Use `high` for the last look only: it takes longer, but shows the real shadows. Look at **every close-up of a face** with it before the final render: smudges from grazing sun show in neither a draft nor a plain preview.

A preview renders everything from the first to the last frame you name. In quick mode that is fine: ask for the whole film once, then every other frame of it comes at once. With `high`, stay within about 40 frames.

## The score
Look at one picture of each shot, **as small as on a phone** (320 wide), and give 0, 1 or 2 for each line. Be the viewer, not the maker.

| | 0 | 2 |
|---|---|---|
| Place | I don't know where we are | clear within 2 s |
| Goal | I need the title | I see what they try to do |
| Every joke | small, covered, dark or too short | large, lit, held for 10 frames or more |
| Bodies | stiff in a wrong way, drifting, in walls | get ready, do it, settle, hold |
| Faces and heads | look anywhere | show me where to look |
| Camera | jumps sides, cuts into holds | I never notice it |
| Light | flat black or white | every face readable |
| Sound | contacts are silent | each contact on its frame |
| Ending | stops | is the best second of the film |
| Fair play | near an existing film | nobody could name one |

Write the score and **the three worst problems** in `film.md`, fix those three, and look again. 16 or more, and no 0: send the user the quick draft (`render` with `draft`). The full quality comes after their notes.

## In the finished film
- The user has seen a draft of it and said it is good.
- `status` says nothing about black or frozen parts, and the loudest point is under 0 dB.
- Look at frames of the MP4 itself, two on each side of every cut.
- Size, frame rate and length are what was asked for.

## Replacing one shot
Render only its frames: `render(project, "fix.mp4", first=348, last=397)`. Particles are born from the first frame you render on: begin before the effect starts, and cut the run-up off. Then put it in (frame numbers at 24 fps):
```
ffmpeg -i film.mp4 -i fix.mp4 -filter_complex "[1:v]setpts=PTS+348/24/TB[f];[0:v][f]overlay=enable='between(n,348,397)':eof_action=pass[v]" -map "[v]" -map 0:a -c:a copy -crf 16 film-v2.mp4
```
The old sound stays. **If only sound changed**, no picture has to be rendered again: render a draft of the new version and put its sound under the finished picture:
```
ffmpeg -i film.mp4 -i draft.mp4 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k film-v2.mp4
```

## Telling the user
What it is, how long, where it is. What you checked, and what you could not: the sound. Any weak spot you know about. One question at most.
Over 30 MB, make a smaller copy for phones: `ffmpeg -i film.mp4 -crf 24 -preset slow film-phone.mp4`.
