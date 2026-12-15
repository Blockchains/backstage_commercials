# Billboard Slots — AI Product Placement for Film and TV

Billboard Slots (repository `backstage_commercials`) places products naturally into the background of film and TV scenes.

The app was previously called BackstageCommercials. A vision LLM picks a stable shot and a placement position, xAI image editing blends the product into the frame (no GPU needed), the product is carried across the shot, and the result page's scene pop-up links the viewer to the advertiser's product page (or a generic web shopping search).

## Architecture

```
backstage_commercials/
├── client/              # React 19 + Vite frontend
│   ├── src/App.jsx      # upload -> processing -> result flow
│   └── dist/            # production build (served by Flask when present)
├── server/              # Flask API + shopping agents (for self-hosting)
│   ├── app.py           # API routes, render jobs, serves client/dist
│   ├── processor.py     # background render pipeline
│   └── agents/
│       ├── find_product.py    # vision LLM identifies the product, returns web shopping search links
│       ├── search_similar.py  # similar products as web shopping search URLs
│       ├── shopping.py          # generic shopping search URL helpers
│       └── add_to_cart.py     # returns the product page or shopping search URL
├── ml/                  # placement pipeline
│   ├── _llm.py          # provider selection: xAI -> Gemini -> OpenRouter
│   ├── select_frame.py  # scene cut detection & shot scoring
│   ├── insert_product.py# iterative LLM placement with evaluation feedback
│   ├── xai_insert.py    # CPU-free product blending via xAI image editing
│   ├── generate_video.py# frame compositing (optional YOLO person masking)
│   ├── flux.py          # optional GPU FLUX Kontext integration (not used by the server)
│   └── pipeline.py      # command-line end-to-end pipeline
├── scripts/make_sample.py  # generates the demo clip and product PNG
├── tests/               # smoke tests (no keys needed)
└── requirements.txt
```

## Requirements

- Python 3.11+
- Node.js 20+
- ffmpeg on PATH (H.264 output for browsers)
- An API key: `XAI_API_KEY` (preferred), or `GEMINI_API_KEY`, or `OPENROUTER_API_KEY`

## Quick start

```bash
cp .env.example .env          # set XAI_API_KEY
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

cd client && npm ci && npm run build && cd ..
python -m server.app          # http://localhost:8000 serves the API and the built UI
```

For frontend development with hot reload: `cd client && npm run dev` (Vite on http://localhost:5173 proxies API calls to port 8000). If the UI is hosted separately, build it with `VITE_API_BASE=https://your-api-host`.

### Command line

```bash
python -m scripts.make_sample demo-output      # demo-output/sample_clip.mp4 + product_bottle.png
python -m ml.pipeline demo-output/sample_clip.mp4 demo-output/product_bottle.png "water bottle"
# writes renders/cli_output.mp4 plus the intermediate frames in renders/
```

## How a render works

1. **Shot selection**: OpenCV detects shot boundaries and scores background stability; the vision LLM scores the best candidates. Shots longer than 5 s (single-take clips) are split into windows.
2. **Placement**: the vision LLM proposes a bounding box on the middle frame of the chosen shot and a second evaluation pass checks it (up to 4 iterations).
3. **Blending**: with `XAI_API_KEY`, the frame with the product pasted inside a marked box plus the product image are sent to the xAI image editing API (`grok-imagine-image`), which re-renders the product with matching lighting and a contact shadow. Only the box region is copied back. Without xAI (or if the call fails) the transparent product PNG is alpha-composited.
4. **Video**: the blended patch is copied onto every frame of the chosen shot; frames outside the shot are unchanged. The output is H.264/yuv420p with the source audio when present, written to `renders/<job_id>_output.mp4`.
5. **Shopping**: the advertiser can enter a product page URL at upload; the scene pop-up's **Shop** button opens it. "Find this object" and "Similar products" return generic web shopping search URLs (Google Shopping) for the identified product. Product URLs are never invented.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `XAI_API_KEY` | none | xAI key, used first for vision/LLM and for image-edit blending |
| `XAI_MODEL` | `grok-4.3` | xAI chat/vision model |
| `GEMINI_API_KEY` / `GEMINI_MODEL` | none / `gemini-2.5-flash` | Google Gemini fallback |
| `OPENROUTER_API_KEY` / `OPENROUTER_MODEL` | none / `google/gemini-2.5-flash` | OpenRouter fallback |
| `LLM_PROVIDER` | auto | Force `xai`, `gemini` or `openrouter` |
| `PLACEMENT_BACKEND` | `auto` | `paste` disables xAI image editing |
| `XAI_IMAGE_MODEL` | `grok-imagine-image` | xAI image editing model |
| `SHOPPING_SEARCH_BASE` | `https://www.google.com/search?tbm=shop&q=` | Base URL for shopping search links |
| `CORS_ORIGINS` | `*` | Allowed CORS origins |
| `PORT` | `8000` | Server port |

## API

| Route | Body | Response |
|---|---|---|
| `POST /render` | multipart: `video`, `product_image`, `product_name`, `product_description`, `product_price` | `{job_id, status}` |
| `GET /render/status/<job_id>` | | `{status, progress, message}` |
| `GET /render/result/<job_id>` | | `{video_url, frame_url, shot, bbox, placement_source, blend_backend}` |
| `GET /renders/<file>` | | rendered video / frames |
| `POST /find-this-object` | `{job_id}` or `{image_url}` or `{product_name}`, optional `user_prompt` | `{product_name, item_description, search_query, search_url, shop_links}` |
| `POST /select-similar-products` | `{product_description}` | `{shop_links}` |
| `POST /add-it-to-shopping-cart` | `{product_url}` | `{added: false, open_url, message}` |
| `POST /add-it-to-shopping-list` | `{product_url}` | `{added: false, open_url, message}` |
| `GET /health` | | `{status, llm_provider, llm_model}` |

### Shop links

The cart/wishlist endpoints return `open_url`: the supplied product page URL when it is an http(s) URL, otherwise a generic shopping search URL for the product text.


## GPU pipeline (optional)

`ml/flux.py` is the original FLUX.1 Kontext + finegrain LoRA placement step and needs a CUDA GPU with about 24 GB VRAM, `requirements-gpu.txt` and the finegrain-toolbox. The server does not use it; the xAI image editing backend replaces it on CPU-only hosts. YOLO person-occlusion compositing is used only if `ultralytics` is installed.

## Tests

```bash
python -m unittest discover -s tests -v
cd client && npm run lint && npm run build
```

GitHub Actions (`.github/workflows/ci.yml`) runs both on every push.

## Deployment

### GitHub Pages (live site)

The live site is https://blockchains.github.io/backstage_commercials/ and is deployed by `.github/workflows/pages.yml` on every push to `main`. It is fully static and needs no backend: `client/src/pipeline.js` runs the whole pipeline in the browser.

- **Shot selection**: frames are sampled on a canvas and compared with colour-histogram and grayscale differences to find cuts; shots of 1-5 s are ranked by background stability.
- **Placement**: with a visitor's own xAI key (saved only in `localStorage`, sent only to `api.x.ai`) the vision model proposes a box and a critic checks it; without a key a heuristic picks the flattest empty background surface.
- **Blending**: xAI image editing with the key (validated and rejected if it redraws the scene), otherwise an alpha composite with a soft contact shadow.
- **Rendering**: the output is drawn frame by frame on a canvas and recorded with `MediaRecorder` (MP4 when the browser supports it, otherwise WebM), with a download button.
- **Sample result**: "View sample result" shows a precomputed run on the sample clip.

### Self-hosting with Flask

- **Frontend**: static build in `client/dist`, served by Flask or any static host (set `VITE_API_BASE` to the API URL).
- **Backend**: any Python host that can run ffmpeg and background threads (Render, Railway, Fly.io, a small VPS). Use one worker process, because job state is kept in memory, e.g. `gunicorn -w 1 --threads 8 -b 0.0.0.0:$PORT server.app:app`.
- **GPU**: not required.

## License

MIT

## Promo video

`demo-output/billboard-slots-promo.mp4` (also served as the looping header video from `client/public/billboard-slots-promo.mp4`) is a 34 s launch-style edit: a title open, the real Billboard Slots UI recorded at 2x scale (3840x2160 viewport with CSS zoom) with a highlighted cursor, smooth zooms and kinetic step captions, the result and scene pop-up, a before/after wipe on the real footage, and an end card with the site URL. It is silent.

Sources for the sample and promo media:

- **Footage**: Pexels video 29470043, "minimalist interior decor with natural light" (https://www.pexels.com/video/minimalist-interior-decor-with-natural-light-29470043/), used under the Pexels License. `client/public/samples/sample_clip.mp4` is a 10 s, 1280x720 trim of it.
- **Product**: the "AURA" frosted sage-green bottle (`client/public/samples/sample_product.png`) was generated for this project with an image model, and its background was removed.
- **Sample result**: `samples/demo-result.mp4` and `samples/demo-placed.jpg` come from a real pipeline run on the sample clip. The product was placed by the heuristic, then blended with an xAI image edit that was composited back into the placement box.

To rebuild the promo, record the UI with Playwright and composite it with `scripts/promo/rec.py`, `scripts/promo/render.py` and `scripts/promo/poster.py`.

## Features ported from the original Nova version

- Adjuster/critic loop: the critic's rejection reason is now fed back to the placement adjuster on the next attempt, and every attempt is shown in the UI under "How this placement was made".
- Scene-duration product pop-up on the result video, shown only while the chosen shot plays, with a countdown bar and a **Shop** button that opens the advertiser's product page.
- "Find this object" text prompt, a voice command button (Web Speech API), similar-product search, and a similar-products wishlist helper that lists the links to save.
- The detailed shot-evaluation prompt used for frame ranking.
- The Nova provider stays available as an option (`NOVA_API_KEY`, `NOVA_BASE_URL`, `LLM_PROVIDER=nova`).
