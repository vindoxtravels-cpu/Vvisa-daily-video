#!/usr/bin/env python3
"""Final avatar assets: transparent PNGs on one common canvas/anchor, white sticker outline,
halftone-dot shadow, mouth layers aligned to the face.
Run with a Python that has numpy (e.g. ../../Desktop/video-editor/.venv/bin/python) and Chrome + ffmpeg installed.
Outputs: avatar/final/poses/*.png (no mouth, for lip-sync), avatar/final/mouths/*.png, anchor.json"""
import subprocess, re, json, pathlib, sys, tempfile
import numpy as np

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "final"; (OUT / "poses").mkdir(parents=True, exist_ok=True); (OUT / "mouths").mkdir(exist_ok=True)
TMP = pathlib.Path(tempfile.mkdtemp(prefix="avatar_"))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# ---- geometry (final pixels) ----
S = 0.9125                 # px per svg unit  -> head-top..bottom (526 units) = 480 px
W, H = 640, 520            # common canvas; anchor = bottom-centre (320, 520)
ANCHOR = (320, 520)
K = 2                      # supersample
STICKER = 8                # px, white outline
SHADOW_OFF = (9, 9)        # px down-right
SHADOW_BLUR = 7
DOT_PITCH = 7              # px
SHADOW_RGB = (0x1A, 0x1A, 0x1E)

def sh(cmd, **kw): return subprocess.run(cmd, check=True, capture_output=True, **kw)

def render(svg_text, name):
    p = TMP / f"{name}.svg"; p.write_text(svg_text)
    png = TMP / f"{name}.png"
    f = S * K
    sh([CHROME, "--headless", "--disable-gpu", "--default-background-color=00000000",
        f"--force-device-scale-factor={f}", "--window-size=600,640", f"--screenshot={png}", f"file://{p}"])
    return png

def read_rgba(png):
    d = sh(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(png)]).stdout.decode().strip().split(",")
    w, h = int(d[0]), int(d[1])
    raw = sh(["ffmpeg", "-v", "error", "-i", str(png), "-f", "rawvideo", "-pix_fmt", "rgba", "-"]).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 4).astype(np.float32) / 255.0

def write_rgba(arr, path):
    a = (np.clip(arr, 0, 1) * 255 + .5).astype(np.uint8)
    h, w, _ = a.shape
    sh(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-i", "-", str(path)], input=a.tobytes())

def place(img):
    """put a chrome render on the 2x working canvas, svg x=300 at canvas centre, svg bottom at canvas bottom."""
    Wk, Hk = W * K, H * K
    h, w, _ = img.shape
    f = w / 600.0
    ox = int(round(Wk / 2 - 300 * f)); oy = Hk - h
    canvas = np.zeros((Hk, Wk, 4), np.float32)
    x0, y0 = max(ox, 0), max(oy, 0)
    sx0, sy0 = x0 - ox, y0 - oy
    cw = min(Wk - x0, w - sx0); ch = min(Hk - y0, h - sy0)
    canvas[y0:y0 + ch, x0:x0 + cw] = img[sy0:sy0 + ch, sx0:sx0 + cw]
    return canvas

def shift(a, dx, dy):
    out = np.zeros_like(a)
    h, w = a.shape
    ys, yd = (slice(0, h - dy), slice(dy, h)) if dy >= 0 else (slice(-dy, h), slice(0, h + dy))
    xs, xd = (slice(0, w - dx), slice(dx, w)) if dx >= 0 else (slice(-dx, w), slice(0, w + dx))
    out[yd, xd] = a[ys, xs]
    return out

def dilate(a, r):
    """approx. disk dilation: alternate plus / square 3x3 steps (octagon)."""
    for i in range(r):
        if i % 2 == 0:
            a = np.maximum.reduce([a, shift(a, 1, 0), shift(a, -1, 0), shift(a, 0, 1), shift(a, 0, -1)])
        else:
            a = np.maximum.reduce([a] + [shift(a, dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)])
    return a

def box_blur(a, r, passes=3):
    k = 2 * r + 1
    for _ in range(passes):
        for ax in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(2)], mode="edge"), axis=ax, dtype=np.float64)
            a = ((np.take(c, range(k, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - k), axis=ax)) / k).astype(np.float32)
    return a

def halftone(g, pitch):
    """g in 0..1 (shadow density) -> dot-screen coverage 0..1, 45deg grid."""
    h, w = g.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    s2 = np.float32(np.sqrt(2))
    u, v = (xx + yy) / s2, (xx - yy) / s2
    cu, cv = np.round(u / pitch) * pitch, np.round(v / pitch) * pitch
    cx, cy = (cu + cv) / s2, (cu - cv) / s2
    gi = g[np.clip(cy.round().astype(int), 0, h - 1), np.clip(cx.round().astype(int), 0, w - 1)]
    r = 0.74 * pitch * np.sqrt(np.clip(gi, 0, 1))
    d = np.hypot(u - cu, v - cv)
    return np.clip((r - d) / 1.4 + .5, 0, 1) * (gi > 0.02)

def over(top, bot):
    """premultiplied-aware 'over' for straight RGBA float arrays."""
    ta, ba = top[..., 3:], bot[..., 3:]
    oa = ta + ba * (1 - ta)
    rgb = (top[..., :3] * ta + bot[..., :3] * ba * (1 - ta)) / np.maximum(oa, 1e-6)
    return np.concatenate([rgb, oa], -1)

def downsample(img):
    h, w, _ = img.shape
    a = img[..., 3:]
    pm = np.concatenate([img[..., :3] * a, a], -1).reshape(h // K, K, w // K, K, 4).mean((1, 3))
    rgb = pm[..., :3] / np.maximum(pm[..., 3:], 1e-6)
    return np.concatenate([rgb, pm[..., 3:]], -1)

def sticker_shadow(fig):
    a = fig[..., 3]
    outline = dilate(a, STICKER * K)
    # keep the half-body flat at the bottom edge: no outline/shadow along the cut
    sil = outline
    sx, sy = SHADOW_OFF[0] * K, SHADOW_OFF[1] * K
    g = box_blur(shift(sil, sx, sy), SHADOW_BLUR * K)
    g = np.clip(g * 1.25, 0, 1)
    dots = halftone(g, DOT_PITCH * K)
    shadow = np.zeros_like(fig); shadow[..., :3] = np.array(SHADOW_RGB) / 255.0; shadow[..., 3] = dots * (1 - 0)
    white = np.ones_like(fig); white[..., 3] = outline
    return over(fig, over(white, shadow))

def main():
    poses = sorted(p for p in (ROOT / "poses").glob("*.svg"))
    info = {"canvas": [W, H], "anchor_bottom_centre": list(ANCHOR), "figure_height_px": 480,
            "scale_px_per_svg_unit": S, "sticker_px": STICKER, "poses": [], "mouths": []}
    for p in poses:
        svg = re.sub(r'<g id="mouth">.*?</g>\n', '', p.read_text(), flags=re.S)
        fig = place(read_rgba(render(svg, p.stem)))
        out = downsample(sticker_shadow(fig))
        write_rgba(out, OUT / "poses" / f"{p.stem}.png")
        ys = np.where(fig[..., 3].max(1) > .5)[0]
        info["poses"].append({"name": p.stem, "figure_top_px": float(ys.min() / K), "figure_bottom_px": float((ys.max() + 1) / K)})
        print("pose", p.stem, "figure rows", ys.min() / K, "->", (ys.max() + 1) / K)
    for m in sorted((ROOT / "mouths").glob("*.svg")):
        if m.stem.startswith("_"): continue
        lay = place(read_rgba(render(m.read_text(), "m_" + m.stem)))
        write_rgba(downsample(lay), OUT / "mouths" / f"{m.stem}.png")
        info["mouths"].append(m.stem)
    (OUT / "anchor.json").write_text(json.dumps(info, indent=2))
    print("done", OUT)

if __name__ == "__main__":
    main()
