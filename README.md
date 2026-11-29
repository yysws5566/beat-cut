# beat-cut · 丢首歌自动剪卡点视频

[![license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![python](https://img.shields.io/badge/python-3.10%2B-3776AB.svg)](#环境要求)
[![ai](https://img.shields.io/badge/LLM%20API-%E4%B8%8D%E9%9C%80%E8%A6%81-success.svg)](#三大特点)
[![tests](https://github.com/yysws5566/beat-cut/actions/workflows/ci.yml/badge.svg)](https://github.com/yysws5566/beat-cut/actions/workflows/ci.yml)

<p align="center">
  <img src="docs/banner.png" alt="beat-cut · 丢一首歌，自动剪卡点视频" width="100%">
</p>

<p align="center">
  <video src="https://github.com/yysws5566/beat-cut/raw/main/docs/demo.mp4" controls muted playsinline width="100%"></video>
  <br>
  <sub>画面来自仓库自带的一键自演示，20 秒 · <a href="https://github.com/yysws5566/beat-cut/blob/main/docs/demo.mp4">视频打不开就点这里</a></sub>
</p>

> 丢一首歌和素材，自动踩着**真实鼓点**剪卡点视频：重音配最炸画面、快闪大字、倒放混切全自动，几分钟出片。
> Auto-cut beat-synced flash videos from your music and clips — cuts land on real drum hits, not guesswork.

![demo](docs/demo.gif)

> 上图由本仓库自带的一键自演示现场生成（纯色素材 + 合成鼓点 → 踩点切镜/白闪/镜像/大字快闪），非手工剪辑。

## 为什么是「真卡点」

多数「卡点」工具按固定节拍猜切点。这里 **BGM 是主时钟**：librosa 从音乐里检出真实鼓点/onset，切点全部落在拍子上——重音刀配 punch 缩放 + 白闪，普通刀按画面运动强度选镜头，隔刀镜像、穿插倒放，高潮段自动加密到每拍一刀。

| 风格 | 切法 | 适合 |
|---|---|---|
| `flash` | 全程每拍一刀，重音 punch+白闪，隔 3 刀镜像 | 产品快闪、穿搭卡点 |
| `standard` | 平稳段两拍一刀缓推，高潮每拍一刀 | 旅行 vlog 混剪 |
| `build` | 前段四拍一刀铺垫，进高潮全特效 | 先抑后扬的燃向 |

## 三大特点

1. **不依赖任何大模型 API**：鼓点检测、选镜、渲染全是本地确定性执行（librosa + ffmpeg/moviepy），没有 key 也能跑
2. **可复现 + 断点续跑**：同 BGM/风格/种子 = 同一批成片；同参数重跑跳过已出的只补缺，素材归一化缓存跨次复用
3. **给 Claude Code 当技能用**：`SKILL.md` 已配好触发词——你说「用这首歌剪条快闪」，Claude 帮你把关 BGM 授权、选风格、调参数

## 快速开始

```bash
# 1. 装依赖（Python 3.10+）
pip install numpy soundfile librosa moviepy pillow pyyaml ruamel.yaml imageio-ffmpeg

# 2. 一键自演示：现场造素材+鼓点 → 踩点出片 → 自校验（约 1-2 分钟）
python scripts/demo_smoke.py

# 3. 真实出片
python scripts/import_materials.py --dir "你的视频素材文件夹"
python scripts/make_beat_video.py --bgm "卡点.mp3" --style flash --duration 15 --words "夏天 旅行 自由"
# 成片在 engine/output/ 下；Windows 无 ffmpeg 先跑 python scripts/setup_env.py --ffmpeg
```

## 环境要求

- Python 3.10+（Windows 10/11、Linux 均可；CI 在 ubuntu 上跑通全链路）
- ffmpeg（Windows 用 `setup_env.py --ffmpeg` 一键装，Linux/Mac 用包管理器）
- 音乐节奏越强卡点感越炸，抒情的切不出效果（这是物理，不是 bug）

## 法律与合规

- BGM 必须是**本人创作或已获授权**的音乐；本工具不内置、不分发任何版权音乐
- 详见 [`references/compliance.md`](references/compliance.md) 与 [`免责声明.md`](免责声明.md)（现状提供、零责任）

## 姊妹项目

[browser-farm](https://github.com/yysws5566/browser-farm)（Agent 浏览器池）· [adflow](https://github.com/yysws5566/adflow)（信息流广告视频混剪，本仓库引擎与其同源）· [agent-skills-zh](https://github.com/yysws5566/agent-skills-zh)（技能合集）
