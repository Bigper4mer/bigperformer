---
name: video-editing-nle
description: NLE editing workflows and troubleshooting guidance for DaVinci Resolve, Premiere Pro, and mobile editors. Use when handling timeline issues, export settings, performance bottlenecks, or standardized edit pipelines.
---

# Traditional Video Editing NLE Skills

## Objective

To provide immediate, expert-level technical assistance to the editor during creative direction and video implementation phases, covering desktop and mobile ecosystems.

## 1. DaVinci Resolve Studio

- **Color Grading:** Node-based workflows. Prioritize CST (Color Space Transform) nodes before applying Rec.709 LUTs to log footage.
- **Fusion:** Use for advanced motion tracking and text integration.
- **Export (Delivery):** For social media, export H.265, MP4 format, matching source frame rate, restricted to 80,000 Kbps for high-quality compression without artifacting.

## 2. Adobe Premiere Pro

- **Workflow:** Utilize proxy workflows (ProRes Proxy) for heavy 4K/8K AI-generated footage.
- **Essential Graphics:** Standardize motion templates (.mogrt) for the project branding across all videos.
- **Audio Routing:** Ensure speech enhancement tools (Essential Sound panel) are applied to vocal tracks before final mixdown.

## 3. Mobile Workflows (CapCut / LumaFusion)

- **CapCut:** Primary tool for rapid UGC ad iteration and TikTok/Reels trending audio syncing. Utilize auto-captions and format specifically for 9:16 vertical delivery.
- **LumaFusion:** Use for on-the-go timeline assembly on iPad, ensuring XML exports are available if conforming is needed in DaVinci later.

## Troubleshooting Protocol

If queried about an editing issue (e.g., "Why is my render failing in Resolve?"):

1. Ask for specific error codes or stage of render failure.
2. Check timeline cache settings and GPU memory allocation.
3. Suggest bypassing color grades or fusion compositions selectively to isolate the bottleneck.
