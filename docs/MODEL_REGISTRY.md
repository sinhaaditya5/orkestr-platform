# Model registry

Verified 2026-12-27 from official repositories and Hugging Face. None of these models is installed, downloaded or
integrated. No weights belong in this repository. Re-read each licence before shipping; this is not legal advice.

| Priority | Model | Verdict |
|---|---|---|
| 1 | TRELLIS.2 | First image-to-3D adapter (Phase 3) |
| 2 | Qwen3-TTS | Optional audio, via hosted API |
| 3 | MapAnything (Apache weights) | Future |
| 4 | Wan-Animate-2 | Future; very expensive to run |
| Hold | Hunyuan3D-2 | Licence excludes the EU, UK and South Korea |

## TRELLIS.2
- Repo: https://github.com/microsoft/TRELLIS.2 · HF: `microsoft/TRELLIS.2-4B` (~16 GB)
- Licence: MIT. Dependencies `nvdiffrast` and `nvdiffrec` have their own NVIDIA licences: **review before commercial use**.
- Hardware: NVIDIA GPU with 24 GB or more, Linux, CUDA (12.4 recommended). Verified by authors on A100 and H100.
- Input: image. Output: textured PBR mesh (export GLB).
- API: none hosted by Microsoft; no HF inference provider. A public HF Space demo exists.
- Deploy: own container behind the GPU adapter on a serverless GPU host.

## Hunyuan3D-2
- Repo: https://github.com/Tencent-Hunyuan/Hunyuan3D-2 · HF: `tencent/Hunyuan3D-2` (2.1: `tencent/Hunyuan3D-2.1`)
- Licence: Tencent Hunyuan 3D 2.0 Community Licence. **Does not apply in the EU, UK or South Korea, and forbids using
  the model or its outputs there.** Separate licence needed above 1 million monthly active users (measured at release).
  Outputs may not be used to improve other AI models.
- Hardware: about 6 GB VRAM for shape, 16 GB with texture. Lists macOS support; we do not rely on it.
- Input: image (multi-view variant exists). Output: mesh (GLB). API: ships `api_server.py`; no HF inference provider.
- Recommendation: do not integrate into a global product without legal advice or geo-restriction.
- Tried 2026-12-27 on the public HF Space: image-to-shape produced a mesh; texture generation was unavailable there;
  the text prompt returned an error. This was a manual trial, not an integration.

## Qwen3-TTS
- Repo: https://github.com/QwenLM/Qwen3-TTS · HF: `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` and 0.6B variants
- Licence: Apache-2.0. Commercial use allowed. Voice cloning needs the speaker's recorded consent.
- Hardware: CUDA GPU (examples use `cuda:0`). Input: text, optional reference audio or voice description. Output: audio.
- API: Alibaba DashScope; HF inference provider mapping to Replicate.
- Deploy: hosted API first. Self-host only if volume justifies it.

## Wan-Animate-2
- Repo: https://github.com/Wan-Video/Wan-Animate-2 · HF: `Wan-AI/Wan2.2-Animate-2-14B` (~83 GB)
- Licence: Apache-2.0.
- Hardware: defaults tuned for 8× A800 (720p); 480p tested on 2× A800. Diffusers pipeline available.
- Input: reference image, driving video, prompt. Output: video. API: none on HF; ModelScope demo.
- Recommendation: defer. Use only through a hosted provider once demand is proven.

## MapAnything
- Repo: https://github.com/facebookresearch/map-anything
- HF: `facebook/map-anything-apache` (Apache-2.0, commercial) · `facebook/map-anything` (**CC-BY-NC 4.0, non-commercial**)
- Code licence: Apache-2.0. Use only the `-apache` weights.
- Hardware: CUDA GPU; memory grows with view count (their docs: up to 2000 views on 140 GB).
- Input: images, optionally intrinsics, poses, depth. Output: metric 3D points, depth, camera poses (not a finished mesh).
- API: none hosted; HF Space demo. Recommendation: future multi-view reconstruction.

## Coding models
See `AI_MODEL_STRATEGY.md`.
