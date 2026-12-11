---
name: video-photo-montage-ffmpeg
description: Complete video editing, photo retouching, FFmpeg media pipelines, color grading (Rec.709/Rec.2020/Log), codecs & bitrates (H.264/HEVC/ProRes/AV1), audio loudness (EBU R128 -14 LUFS), aspect ratio reframing, subtitles, and thumbnail/image optimization. Use for video/photo montage, FFmpeg commands, NLE workflows (DaVinci/Premiere/CapCut), or audio-visual delivery specs.
---

# Video & Photo Montage, Color Grading & FFmpeg Pipelines

Production reference + deterministic Python calculator (`scripts/media_calc.py`).

## Core Media Production Laws & Standards

### 1. Video Codecs, Bitrate & Delivery Rules
- **File size formula:** $\text{Size (MB)} = \frac{(\text{Video kbps} + \text{Audio kbps}) \times \text{Duration (s)}}{8 \times 1024}$
- **CRF quality targets:**
  - `libx264`: CRF 17–20 (master/archival), CRF 21–23 (web 1080p).
  - `libx265`: CRF 20–24 (4K streaming).
  - `ProRes 422 / HQ`: Intra-frame mezzanine editing (zero inter-frame decode lag in DaVinci/Premiere).
- **Chroma & Pixel Format:** Always force `-pix_fmt yuv420p` for universal web/mobile H.264 compatibility; use `yuv422p10le` for 10-bit Log grading.
- **GOP & Keyframes:** Keyframe interval $= 2 \times \text{fps}$ (e.g., `-g 60` for 30 fps) for streaming platforms; `-movflags +faststart` for instant web playback.

### 2. Audio Loudness & Sync (EBU R128 / ITU-R BS.1770)
- **Web / YouTube / Reels target:** **$-14\text{ LUFS}$** integrated loudness, **$-1.0\text{ dBTP}$** true peak.
- **Broadcast (EBU R128):** **$-23\text{ LUFS}$** ($\pm 0.5\text{ LU}$).
- **Voice clarity chain:** High-pass filter ($80\text{–}100\text{ Hz}$) $\rightarrow$ gentle de-ess/compression ($3:1$, $-18\text{ dBFS}$ threshold) $\rightarrow$ two-pass `loudnorm` $\rightarrow$ limiter ($-1.0\text{ dBTP}$).
- **J-cut / L-cut editing:** Lead audio $0.3\text{–}1.2\text{ s}$ before visual cut (J-cut) or trail audio after cut (L-cut) to eliminate jarring jump cuts.

### 3. Color Grading & Photo Retouching
- **Color space pipeline:** Camera Log (S-Log3 / C-Log / V-Log) $\rightarrow$ Color Space Transform (CST) to DaVinci Wide Gamut / ACEScct $\rightarrow$ Exposure/WB/Contrast $\rightarrow$ Output CST to Rec.709 Gamma 2.4 (or sRGB for web).
- **Skin tone vectorscope line:** Keep human skin hues aligned near the $123^\circ$ skin-tone indicator line regardless of complexion.
- **Photo Print vs Web DPI:** Print $\ge 300\text{ PPI}$ at target physical size (CMYK / ICC profile); Web $72\text{–}144\text{ PPI}$ in `sRGB IEC61966-2.1` (WebP/AVIF/JPEG 80–85%).

## Deterministic CLI
```bash
python scripts/media_calc.py size --v-kbps 12000 --a-kbps 192 --duration-s 180
python scripts/media_calc.py scale --src-w 3840 --src-h 2160 --target-ratio 9:16
python scripts/media_calc.py printdpi --px-w 4500 --px-h 3000 --dpi 300
python scripts/media_calc.py timecode --frames 5432 --fps 24
```
