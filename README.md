# FBA.ai — Film Background Adplacements with AI

FBA.ai (repository `backstage_commercials`) places products naturally into the background of film and TV scenes.

The app was previously called BackstageCommercials. A vision LLM picks a stable shot and a placement position, xAI image editing blends the product into the frame (no GPU needed), the product is carried across the shot, and the result page links the viewer to the product on Amazon.

## Architecture

```
backstage_commercials/
├── client/              # React 19 + Vite frontend
│   ├── src/App.jsx      # upload -> processing -> result flow
│   └── dist/            # production build (served by Flask when present)
├── server/              # Flask API + Amazon agents
│   ├── app.py           # API routes, render jobs, serves client/dist
│   ├── processor.py     # background render pipeline
│   └── agents/
│       ├── find_product.py    # vision LLM identifies the product, returns Amazon links
│       ├── search_similar.py  # Amazon search (product links or search URL)
│       ├── amazon.py          # Amazon URL helpers + optional Playwright search
│       └── add_to_cart.py     # returns the Amazon link for the user's own browser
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
playwright install chromium   # optional, only for scraping Amazon product links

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
5. **Amazon**: "Find on Amazon" sends the rendered frame and product name to the vision LLM, which returns a search query; the API returns real Amazon search URLs (and product `/dp/` links if Amazon allows the headless search).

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
| `AMAZON_DOMAIN` | `https://www.amazon.com` | Amazon marketplace |
| `AMAZON_SCRAPE` | `true` | Try Playwright to collect product links |
| `CORS_ORIGINS` | `*` | Allowed CORS origins |
| `PORT` | `8000` | Server port |

## API

| Route | Body | Response |
|---|---|---|
| `POST /render` | multipart: `video`, `product_image`, `product_name`, `product_description`, `product_price` | `{job_id, status}` |
| `GET /render/status/<job_id>` | | `{status, progress, message}` |
| `GET /render/result/<job_id>` | | `{video_url, frame_url, shot, bbox, placement_source, blend_backend}` |
| `GET /renders/<file>` | | rendered video / frames |
| `POST /find-it-on-amazon` | `{job_id}` or `{image_url}` or `{product_name}`, optional `user_prompt` | `{product_name, item_description, search_query, search_url, amazon_link}` |
| `POST /select-similar-from-amazon` | `{product_description}` | `{amazon_links}` |
| `POST /add-it-to-shopping-cart` | `{product_url}` | `{added: false, open_url, message}` |
| `POST /add-it-to-shopping-list` | `{product_url}` | `{added: false, open_url, message}` |
| `GET /health` | | `{status, llm_provider, llm_model}` |

### Add to cart / wishlist

Adding an item to a cart or wishlist requires the shopper's own signed-in Amazon session. The server never signs in to Amazon, so these endpoints return `open_url`, and the web UI opens that Amazon product or search page in a new tab where the viewer can add the item themselves.

Amazon often answers automated browsers with HTTP 503, in which case product discovery returns the Amazon search URL for the identified product instead of individual product links.

## GPU pipeline (optional)

`ml/flux.py` is the original FLUX.1 Kontext + finegrain LoRA placement step and needs a CUDA GPU with about 24 GB VRAM, `requirements-gpu.txt` and the finegrain-toolbox. The server does not use it; the xAI image editing backend replaces it on CPU-only hosts. YOLO person-occlusion compositing is used only if `ultralytics` is installed.

## Tests

```bash
python -m unittest discover -s tests -v
cd client && npm run lint && npm run build
```

GitHub Actions (`.github/workflows/ci.yml`) runs both on every push.

## Deployment

- **Frontend**: static build in `client/dist`, served by Flask or any static host (set `VITE_API_BASE` to the API URL).
- **Backend**: any Python host that can run ffmpeg and background threads (Render, Railway, Fly.io, a small VPS). Use one worker process, because job state is kept in memory, e.g. `gunicorn -w 1 --threads 8 -b 0.0.0.0:$PORT server.app:app`.
- **GPU**: not required.

## License

MIT

## Promo video

`demo-output/fba-promo.mp4` (also served as the looping header video from `client/public/fba-promo.mp4`) is a screen recording of the real app doing a full run. Rebuild it with the server running:

```bash
python -m scripts.make_sample demo-output
python scripts/record_promo.py     # records the UI with Playwright and writes step markers
bash scripts/build_promo.sh        # adds title/end cards and captions, writes MP4 + poster
```

## Features ported from the original Nova version

- Adjuster/critic loop: the critic's rejection reason is now fed back to the placement adjuster on the next attempt, and every attempt is shown in the UI under "How this placement was made".
- Scene-duration product pop-up on the result video, shown only while the chosen shot plays, with a countdown bar and a link to Amazon.
- "Find this ... on Amazon" text prompt, a voice command button (Web Speech API), similar-product search, and a similar-products wishlist helper that lists the links to save.
- The detailed shot-evaluation prompt used for frame ranking.
- Amazon Nova stays available as an optional provider (`NOVA_API_KEY`, `LLM_PROVIDER=nova`).
