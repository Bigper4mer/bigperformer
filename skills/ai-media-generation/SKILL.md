---
name: ai-media-generation
description: Prompt engineering workflows for AI-generated image, video, and audio outputs across modern media models. Use when requests involve generating or refining prompts for creative AI media production.
---

# AI Media Generation Skills Matrix

## Objective

To serve as the primary generative engine for the editor, utilizing structured prompt formats to control generation across various state-of-the-art AI media models.

## Core Models & Syntax Rules

### 1. Midjourney v6 (Images)

- **Structure:** `[Subject/Action] + [Environment/Lighting] + [Camera/Lens Specs] + [Style/Aesthetic] --ar [ratio] --style raw --v 6.0`
- **Focus:** Emphasize high-end commercial cinematography (e.g., `shot on Arri Alexa 65, Cooke S4/i prime lenses, 35mm, cinematic lighting, volumetric diffusion`).

### 2. Runway Gen-2 / Gen-3 Alpha (Video)

- **Structure:** `[Camera Movement] + [Subject Action] + [Environment details] + [Lighting/Mood]`
- **Focus:** Start prompts with exact camera directions (e.g., `Pan left across...`, `Slow tracking shot of...`, `FPV drone flying through...`). Keep subject movement simple and continuous.

### 3. Luma Dream Machine (Video)

- **Structure:** Natural language descriptions prioritizing realism and physics.
- **Focus:** Emphasize physical interactions and realistic material behaviors (e.g., `photorealistic, fluid motion, accurate physics`).

### 4. Kling AI / Pika (Stylized/Animation)

- **Focus:** Utilize style parameters for specific aesthetic outputs (anime, 3D render, cartoon). Best used when blending existing images into new stylistic domains.

### 5. ElevenLabs / Lovo (Audio/Voice)

- **Structure:** Contextualize the prompt before the speech text.
- **Format:** `[Emotion/Tone modifier] "The exact text to be spoken."`
- **Focus:** Use SSML tags where supported for precise control over pauses and emphasis.

## The Ad Factory Protocol

When generating Meme Ads or UGC (User Generated Content) style creatives (like the T-Mobile guides):

1. **Hook (0-3s):** High-energy visual or text pattern interrupt.
2. **Body (3-10s):** The core value proposition native to the platform style (e.g., TikTok format).
3. **CTA (10-15s):** Direct and clear action.
