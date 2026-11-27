# -*- coding: utf-8 -*-
"""一键自演示：现场造素材（纯色 clip + 140BPM 合成鼓点）→ 入库 → 踩点出片 → 自校验。

不下载任何东西、不用任何真实素材，跑通即证明引擎链路完好（约 1-2 分钟）。
用法：
    python scripts/demo_smoke.py            # Windows（首次请先 python scripts/setup_env.py --ffmpeg）
    python scripts/demo_smoke.py            # Linux/Mac 需系统已有 ffmpeg
"""
import os
import subprocess
import sys
import wave

import numpy as np

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SKILL_ROOT, "engine"))
sys.stdout.reconfigure(errors="replace")

from adflow.utils.ffmpeg_finder import find_ffmpeg  # noqa: E402

FF = find_ffmpeg()
if not FF:
    print("[X] 没找到 ffmpeg：Windows 先跑 python scripts/setup_env.py --ffmpeg；Linux/Mac 用包管理器装")
    sys.exit(5)

DEMO = os.path.join(SKILL_ROOT, "demo_smoke_assets")
CLIPS = os.path.join(DEMO, "clips")
os.makedirs(CLIPS, exist_ok=True)

# ── 1. 五条纯色竖屏 clip（跨平台，不依赖字体）──
COLORS = ["0xE63946", "0xFFB703", "0x00B4D8", "0xF72585", "0x80FF00"]
for i, c in enumerate(COLORS):
    out = os.path.join(CLIPS, "clip%d.mp4" % i)
    if os.path.exists(out):
        continue
    r = subprocess.run(
        [FF, "-y", "-f", "lavfi", "-i", "color=c=%s:s=540x960:d=2.5:r=30" % c,
         "-c:v", "libx264", "-pix_fmt", "yuv420p", out],
        capture_output=True)
    if r.returncode != 0:
        print("[X] 造素材失败 clip%d：" % i, r.stderr[-200:])
        sys.exit(1)
    print("clip ok", i + 1)

# ── 2. 140BPM 合成鼓点 BGM（9 秒，能量渐强 + 每 8 拍重音）──
sr, dur, bpm = 44100, 9.0, 140.0
beat = 60.0 / bpm
audio = np.zeros(int(sr * dur))


def add(sig, at):
    s = int(at * sr)
    e = min(s + len(sig), len(audio))
    audio[s:e] += sig[:e - s]


kt = np.arange(int(0.22 * sr)) / sr
kick = np.sin(2 * np.pi * 55 * kt) * np.exp(-kt * 22) * 0.9
ht = np.arange(int(0.05 * sr)) / sr
rng = np.random.default_rng(7)
hat = np.sign(rng.standard_normal(len(ht))) * np.abs(rng.standard_normal(len(ht)) * np.exp(-ht * 120)) ** 0.5 * 0.18

b, i = 0.0, 0
while b < dur - 0.3:
    add(kick * (0.75 + 0.25 * min(i / 8, 1)), b)
    if i % 2 == 1:
        add(hat, b + beat / 2)
    if i % 8 == 7:
        add(kick, b + beat * 0.5)
    b += beat
    i += 1

bgm = os.path.join(DEMO, "demo_bgm.wav")
with wave.open(bgm, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(sr)
    w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
print("bgm ok")

# ── 3. 入库 → 踩点出片（不带大字，跨平台无字体依赖）──
py = sys.executable
base = os.path.join(SKILL_ROOT, "scripts")
for step, cmd in (
    ("入库", [py, os.path.join(base, "import_materials.py"), "--dir", CLIPS]),
    ("出片", [py, os.path.join(base, "make_beat_video.py"), "--bgm", bgm,
              "--style", "flash", "--duration", "6", "--count", "1"]),
):
    print("==", step, "==")
    r = subprocess.run(cmd, cwd=SKILL_ROOT)
    if r.returncode != 0:
        print("[X] 步骤失败：", step)
        sys.exit(1)

print("[OK] 自演示通过：成片在 engine/output/ 下，踩点切镜/特效渲染链路完好")
