---
name: computer-vision-opencv
description: "Use this skill to measure visual changes across a sequence."
---

# Measure visual changes across a sequence

Start from the current brief and available source files. Identify what is approved and what may change. Ask only for missing inputs that affect the result.

## Method

1. Decode in display order, record timestamps and define a region of interest.
2. Compare motion or edge masks against a known good frame.
3. Report suspicious ranges and inspect them visually before declaring a fault.

## Deliverable

Return an edit decision with source timecodes, action, reason and verification. Distinguish an untested recommendation from a change verified against the export.

Preserve originals. Obtain approval before spending money, distributing files or publishing.
