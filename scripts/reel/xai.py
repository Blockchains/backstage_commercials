import os, sys, json, time, base64, urllib.request
K = os.environ['XAI_API_KEY']
def call(method, path, body=None):
    req = urllib.request.Request('https://api.x.ai/v1' + path, method=method, data=json.dumps(body).encode() if body else None,
        headers={'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=300) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, e.read().decode()[:800], flush=True); raise
def b64(p, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())
def dl(url, out):
    urllib.request.urlretrieve(url, out)
def wait(rid, out):
    while True:
        r = call('GET', '/videos/' + rid)
        st = r.get('status')
        if st == 'done' or (r.get('video') and r['video'].get('url')):
            dl(r['video']['url'], out); print('OK', out, flush=True); return
        if st in ('failed', 'expired'): print('FAIL', out, json.dumps(r)[:600], flush=True); return
        time.sleep(6)
mode = sys.argv[1]
if mode == 'vedit':   # src.mp4 prompt out.mp4
    r = call('POST', '/videos/edits', {'model': 'grok-imagine-video', 'prompt': sys.argv[3], 'video': {'url': b64(sys.argv[2], 'video/mp4')}})
    print('rid', r.get('request_id'), flush=True); wait(r['request_id'], sys.argv[4])
elif mode == 'iedit': # src.png prompt out.png
    r = call('POST', '/images/edits', {'model': 'grok-imagine-image-2.0', 'prompt': sys.argv[3], 'image': {'url': b64(sys.argv[2], 'image/png'), 'type': 'image_url'}, 'response_format': 'b64_json'})
    d = r['data'][0]
    if d.get('b64_json'): open(sys.argv[4], 'wb').write(base64.b64decode(d['b64_json']))
    else: dl(d['url'], sys.argv[4])
    print('OK', sys.argv[4], flush=True)
elif mode == 'i2v':   # img prompt out.mp4 duration
    r = call('POST', '/videos/generations', {'model': 'grok-imagine-video-1.5', 'prompt': sys.argv[3], 'image': {'url': b64(sys.argv[2], 'image/png')}, 'duration': int(sys.argv[5]), 'resolution': '1080p', 'aspect_ratio': '16:9'})
    print('rid', r.get('request_id'), flush=True); wait(r['request_id'], sys.argv[4])
