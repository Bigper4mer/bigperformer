---
name: audio-engineering
description: Audio engineering playbook for dialogue cleanup, EQ, compression, mastering targets, and ad/podcast-ready delivery. Use when mixing, mastering, restoration, or audio chain troubleshooting is requested.
---

# Audio Engineering Skills

## Objective

To ensure pristine audio quality across all Studio (and subsidiary) marketing materials, voice agents, and commercial projects by providing the editor with expert audio chains and troubleshooting matrixes.

## Core Audio Chains (Commercial Standard)

### 1. Dialogue Processing (AI Voice Agents & Interviews)

- **Noise Reduction:** RX Advanced (Voice De-noise) before any dynamic processing.
- **Subtractive EQ:** High-pass filter at 80Hz. Cut boxiness around 250-400Hz.
- **Compression:** Fast attack (2-5ms) / Medium Release (100ms) with a 3:1 ratio to keep vocal upfront.
- **Additive EQ:** Slight air boost (+2dB) at 10kHz+ for clarity.
- **De-Esser:** Target 6kHz-9kHz to tame sibilance.
- **Limiting:** Ceiling at -1dBTP (True Peak), targeting -16 LUFS to -14 LUFS for streaming platforms.

### 2. Commercial / Ad Mixing

- **Duckng/Sidechain:** Ensure music bed dips 4-6dB when dialogue is present (Sidechain compression triggered by the vocal bus).
- **SFX (Sound Effects):** Layer risers, impacts, and whooshes. EQ out the mid-range of SFX to make room for dialogue.
- **Master Bus:** Mild bus compression (Glue compressor, slow attack, fast release) and a final True Peak Limiter.

## Platform Standards (Delivery)

- **YouTube/Social Media:** Target -14 LUFS integrated. Max True Peak at -1.0 dBTP.
- **Podcast/Audio-only:** Target -16 LUFS integrated. Max True Peak at -1.0 dBTP.

## Synthesis & AI Audio

- Use ElevenLabs / Lovo AI for primary voice generation, but ALWAYS process the raw export through the **Dialogue Processing** chain above to remove structural synthesis artifacts and add warmth.
