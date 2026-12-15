import json, shutil, time
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT = Path('/workspace/billboard-slots/promo/raw'); shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
S = '/workspace/backstage_commercials/client/public/samples'
CURSOR = r'''
(() => {
 const c = document.createElement('div'); c.id='__cur';
 c.style.cssText='position:fixed;left:0;top:0;width:44px;height:44px;z-index:99999;pointer-events:none;transform:translate(-100px,-100px);filter:drop-shadow(0 3px 5px rgba(15,23,42,.35))';
 c.innerHTML='<svg viewBox="0 0 24 24" width="44" height="44"><path d="M4 2 L4 19 L8.5 15 L11.5 21.5 L14.3 20.2 L11.3 13.8 L17.5 13.8 Z" fill="#111827" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>';
 const halo=document.createElement('div'); halo.style.cssText='position:fixed;left:0;top:0;width:64px;height:64px;border-radius:50%;background:radial-gradient(circle,rgba(142,47,227,.38),rgba(142,47,227,.12) 60%,rgba(142,47,227,0) 72%);z-index:99997;pointer-events:none;transform:translate(-200px,-200px)';
 const ring=document.createElement('div');
 ring.style.cssText='position:fixed;left:0;top:0;width:76px;height:76px;border-radius:50%;border:5px solid rgba(142,47,227,.85);background:rgba(142,47,227,.18);z-index:99998;pointer-events:none;opacity:0;transform:translate(-100px,-100px)';
 const add=()=>{document.documentElement.appendChild(c);document.documentElement.appendChild(ring);document.documentElement.appendChild(halo);};
 if (document.body) add(); else addEventListener('DOMContentLoaded', add);
 addEventListener('mousemove', e=>{c.style.transform=`translate(${e.clientX}px,${e.clientY}px)`; ring.style.left=(e.clientX-38)+'px'; halo.style.left=(e.clientX-26)+'px'; halo.style.top=(e.clientY-26)+'px'; ring.style.top=(e.clientY-38)+'px';}, true);
 addEventListener('mousedown', ()=>{ring.style.transition='none'; ring.style.opacity='1'; ring.style.transform='scale(.6)'; requestAnimationFrame(()=>{ring.style.transition='transform .45s ease-out, opacity .45s'; ring.style.transform='scale(1.3)'; ring.style.opacity='0';});}, true);
})();
'''
marks=[]; boxes={}
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={"width":3840,"height":2160}, record_video_dir=str(OUT), record_video_size={"width":3840,"height":2160})
    ctx.add_init_script(CURSOR)
    pg=ctx.new_page()
    t0=time.time()
    mark=lambda n: marks.append({"step":n,"t":round(time.time()-t0,2)})
    def box(sel, name):
        bb = pg.locator(sel).first.bounding_box()
        if bb: boxes[name]={k: round(v*2) for k,v in bb.items()}  # device px (zoom 2)
    def move(sel, steps=30):
        bb=pg.locator(sel).first.bounding_box()
        pg.mouse.move(bb["x"]+bb["width"]/2, bb["y"]+bb["height"]/2, steps=steps)
    def smooth_scroll(sel, block='center', ms=1200):
        pg.evaluate("([s,b,ms]) => new Promise(res=>{const el=document.querySelector(s);const r=el.getBoundingClientRect();const y0=scrollY;const y1=b==='center'? y0+r.top-(innerHeight-r.height)/2 : y0+r.top-20;const st=performance.now();function f(t){const k=Math.min(1,(t-st)/ms);const e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;scrollTo(0,y0+(y1-y0)*e);k<1?requestAnimationFrame(f):res()}requestAnimationFrame(f)})", [sel, block, ms])
        pg.wait_for_timeout(ms+100)
    pg.goto("http://localhost:4173/backstage_commercials/")
    pg.evaluate("""() => { const v=document.querySelector('.device video'); if (v) { v.pause(); v.removeAttribute('src'); v.load(); v.poster='/backstage_commercials/billboard-slots-promo-poster.png'; } }""")
    pg.evaluate("document.body.style.zoom='2'")
    pg.wait_for_timeout(2500); mark("hero")
    pg.mouse.move(600, 500, steps=5)
    pg.wait_for_timeout(1500)
    # scroll through landing
    mark("scroll_start")
    smooth_scroll('#try', 'start', 4500)
    mark("try_visible")
    pg.wait_for_timeout(600)
    box('[data-testid=load-sample]','load_sample')
    move('[data-testid=load-sample]'); pg.wait_for_timeout(300)
    mark("load_sample_click")
    pg.locator('[data-testid=load-sample]').click(); pg.wait_for_timeout(1800)
    mark("sample_loaded")
    price = pg.get_by_placeholder("e.g. $249.99")
    price.click(); price.press_sequentially("$24.00", delay=90); pg.wait_for_timeout(400)
    url = pg.get_by_test_id("product-url")
    url.click(); url.press_sequentially("https://example.com/shop/aura", delay=45); pg.wait_for_timeout(700)
    mark("form_filled")
    box('[data-testid=render-btn]','render')
    move('[data-testid=render-btn]'); pg.wait_for_timeout(400)
    mark("render_click")
    pg.locator('[data-testid=render-btn]').click()
    pg.wait_for_timeout(300)
    mark("processing_start")
    pg.wait_for_selector("[data-testid=result]", timeout=400000)
    mark("result_ready")
    pg.wait_for_timeout(1200)
    v = pg.get_by_test_id("result-video")
    v.evaluate("v => { v.muted = true; v.currentTime = 0; return v.play(); }")
    mark("playback_start")
    box('[data-testid=result-video]','result_video')
    pg.wait_for_selector("[data-testid=scene-overlay]", timeout=30000)
    mark("popup_shown")
    pg.wait_for_timeout(900)
    box('[data-testid=scene-overlay]','overlay')
    move('[data-testid=scene-overlay]', 25); pg.wait_for_timeout(1200)
    mark("popup_hover")
    pg.wait_for_timeout(2500)
    mark("end")
    vid = pg.video; ctx.close(); shutil.move(vid.path(), OUT/'raw.webm'); b.close()
(OUT/'marks.json').write_text(json.dumps({"marks":marks,"boxes":boxes}, indent=1))
print(json.dumps(marks), json.dumps(boxes))
