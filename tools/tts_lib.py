"""Kokoro TTS helper: synth(texts, out_dir) -> {normalized_text: filename}.
Files are named by md5 of the normalized text, so re-running only renders new phrases."""
import hashlib, json, os, re, subprocess, tempfile

MODEL_DIR = os.environ.get("KOKORO_DIR", os.path.expanduser("~/kokoro"))
MODEL = os.path.join(MODEL_DIR, "kokoro-v1.0.onnx")
VOICES = os.path.join(MODEL_DIR, "voices-v1.0.bin")
REL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"


def ensure_model():
    """pip install kokoro-onnx soundfile, and download the model files once (~350 MB)."""
    os.makedirs(MODEL_DIR, exist_ok=True)
    for f in (MODEL, VOICES):
        if not os.path.exists(f):
            subprocess.run(["curl", "-sSL", "-o", f, REL + os.path.basename(f)], check=True)
_k = None


def norm(t):
    t = re.sub(r"[\[\]]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def key(t):
    return hashlib.md5(norm(t).encode()).hexdigest()[:12]


def synth(texts, out_dir, voice="af_heart", speed=1.0):
    global _k
    import soundfile as sf
    from kokoro_onnx import Kokoro
    os.makedirs(out_dir, exist_ok=True)
    man_path = os.path.join(out_dir, "manifest.json")
    manifest = json.load(open(man_path)) if os.path.exists(man_path) else {}
    for t in dict.fromkeys(norm(x) for x in texts if norm(x)):
        f = key(t) + ".mp3"
        manifest[t] = f
        p = os.path.join(out_dir, f)
        if os.path.exists(p):
            continue
        if _k is None:
            ensure_model()
            _k = Kokoro(MODEL, VOICES)
        spoken = t.replace(" / ", " or ").replace("↔", ",").replace("→", ",")
        samples, sr = _k.create(spoken, voice=voice, speed=speed, lang="en-us")
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            sf.write(w.name, samples, sr)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name,
                            "-codec:a", "libmp3lame", "-q:a", "4", p], check=True)
    json.dump(manifest, open(man_path, "w"), ensure_ascii=False, indent=0)
    return manifest
