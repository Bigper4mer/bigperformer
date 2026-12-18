# Model routing boundary

These names came from the installed upstream skill's model catalog, refreshed September 27, 2026. They are lookup candidates, not a live availability or price guarantee. Verify the returned pending tool/job and stop if it conflicts with the user's explicit restriction. Do not confuse a historical tool/failure in a full-thread response with the current job.

| Requested operation | Recorded tool name |
|---|---|
| Kling 3.0 | `generate_video_kling_v3` |
| Kling 3.0 Omni | `generate_video_kling_v3_omni` |
| Nano Banana Pro image | `generate_image_nano_banana_pro` |
| Nano Banana 2 image | `generate_image_nano_banana_2` |
| GPT Image 2 Auto | `generate_image_gpt_image_2` |
| Upscale existing image | `upscale_image` |

For “Kling only, no Seedance,” use a thumbnail/video-specific job and the documented routing preference. `--include-tools` is not an enforced whitelist and `--exclude-tools` currently has no effect; disclose this limitation before submitting a job requiring strict model exclusivity. Do not rely only on natural-language instructions or inherit a mixed-model lip-sync thread. If the response does not expose enough information to verify the actual tool, do not claim that model was used. An unspecified image model can be chosen by Lovart within the approved image-only scope; this does not authorize video, speech, or extra variants.

No model switch after a rejection or failed job without checking both the applicable safety restriction and the user's provider/model/spend authorization.
