/* Converts an HEVC (iPhone H.265) video to H.264/AAC MP4 in the browser.
 * Single-thread ffmpeg.wasm core, loaded only when an HEVC upload cannot be played directly. */
importScripts("./ffmpeg-core.js");
var corePromise = null;
function getCore() {
  if (!corePromise) {
    var coreURL = new URL("./ffmpeg-core.js", self.location.href).href;
    var wasmURL = new URL("./ffmpeg-core.wasm", self.location.href).href;
    corePromise = createFFmpegCore({ mainScriptUrlOrBlob: coreURL + "#" + btoa(JSON.stringify({ wasmURL: wasmURL })) });
  }
  return corePromise;
}
self.onmessage = async function (e) {
  var id = e.data.id;
  try {
    var core = await getCore();
    core.FS.writeFile("input.bin", new Uint8Array(e.data.buffer));
    var ret = core.exec("-i", "input.bin", "-map", "0:v:0", "-map", "0:a:0?",
      "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
      "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "output.mp4");
    var out = null;
    try { out = core.FS.readFile("output.mp4"); } catch (x) { out = null; }
    try { core.FS.unlink("input.bin"); } catch (x) { /* ignore */ }
    try { core.FS.unlink("output.mp4"); } catch (x) { /* ignore */ }
    if (ret !== 0 || !out || !out.length) throw new Error("convert failed " + ret);
    var copy = out.slice().buffer;
    self.postMessage({ id: id, ok: true, buffer: copy }, [copy]);
  } catch (err) {
    corePromise = null;
    self.postMessage({ id: id, ok: false, error: String(err && err.message || err) });
  }
};
