# Hero reel: sources and credits (repo-internal)

The homepage hero reel (`client/public/billboard-slots-reel.mp4`, `.webm`, poster `billboard-slots-reel-poster.jpg`) is built from free stock footage under the Pexels License (https://www.pexels.com/license/): free to use and modify, no attribution required. Credited here anyway.

| # | Scene | Placed brand | Source | Licence |
|---|-------|--------------|--------|---------|
| 1 | Creator filming a vlog on the sofa | Coca-Cola can | https://www.pexels.com/video/a-man-talking-while-recording-himself-6617459/ | Pexels License |
| 2 | Dumbbell rows in a gym | Nike duffel bag | https://www.pexels.com/video/man-working-out-at-the-gym-7187392/ | Pexels License |
| 3 | Home cook at the stove | Starbucks cup | https://www.pexels.com/video/a-woman-cooking-in-the-kitchen-8051336/ | Pexels License |
| 4 | Unboxing at a table | Huawei Watch and box | https://www.pexels.com/video/a-woman-making-a-vlog-7514348/ | Pexels License |
| 5 | Gamer at a PC setup | Red Bull can | https://www.pexels.com/video/man-playing-video-games-9070184/ | Pexels License |

## How the placements were made

- Each product was added to a keyframe of the source clip with the xAI image edit API (grok-imagine-image-2.0).
- Scene 1 was then animated from the edited keyframe with xAI image-to-video (grok-imagine-video-1.5, 1080p).
- Scenes 2, 3 and 5 composite the edited product region back onto the real footage. The patch is tracked to the camera with OpenCV optical flow (`comp.py`).
- Scene 4 is the edited keyframe with a slow push-in.
- `assemble.py` crossfades the scenes and blends the end into the start, so the loop is seamless.

Brands shown are demo placements only. They are not affiliated with Billboard Slots, and the site says so under the reel.
