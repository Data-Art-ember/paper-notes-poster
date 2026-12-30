---
name: paper-notes-poster
description: Create or critique Paper Notes 3:4 relief posters from a poem, memory or scene, with Xuan paper or scraped plaster, verified chữ Nôm or Hán-Nôm typography and a visual review. Dùng khi tạo hoặc góp ý poster Paper Notes, tranh thơ nổi trên giấy Tuyên hoặc thạch cao.
---

# Paper Notes

Respond in the user's language. Follow the six stages below for a finished poster. For a critique, a prompt or typesetting alone, complete only the requested stages. Read [the art guide](references/luat-my-thuat-tong.md) for the eight design principles, reference matrix, design brief and review rubric. The visual examples are in [references/images](references/images/). Resolve paths relative to this file. Keep work in the user's project, outside the installed skill.

## 1. Read the subject closely

Find the detail that gives the scene its meaning. In Nguyễn Khuyến’s *Thu điếu*, “trong veo” calls for visible stones under clear water and “bé tẻo teo” for open water around a distant skiff. Translate mood, scale, light and season into things the viewer can see. Honor the user's exclusions.

Choose one treatment unless the user asks for both. For a pair, keep the narrative moment and the title consistent.

| Treatment | Material and type |
| --- | --- |
| A · Giấy Tuyên | Warm ivory Xuan paper. Fibres rise into waves, mist or a torn edge. Minh Nguyên Regular, charcoal rule, a descending side caption beside a hairline. The study number is optional. |
| B · Thạch cao | White plaster scraped with a palette knife. Keep scattered pigment next to its source. Minh Nguyên ExtraLight, rule in the accent colour, ascending PAPER / MEMORY, study number at the foot. |

Choose a composition from the subject's spatial structure.

| Composition | Use | Study |
| --- | --- | --- |
| 1 · Enclosed scene | Courtyard, pavilion, garden | A1, B5 |
| 2 · Deep passage | Lane, bridge, colonnade | A2 |
| 3 · Open expanse | Water, mist, mountain ranges | A3, B4 |
| 4 · Vertical interval | A distant temple or fortress separated by fog | B1 |
| 5 · Isolated detail | A window, bough, lantern or still life | B2, B3 |

## 2. Write the plan before generating artwork

Save `PromptPlan.md` in a fresh project output folder. Follow the seven-part template in the guide. For a pair, include a separate art prompt and type settings for A and B. Open the two selected same-treatment, different-subject references before using them. Reserve the four `golden_*` images for comparison.

Plan three visual elements, one mineral accent, deep neutral shadows and about 60–75% quiet paper. Leave the upper left and left margin clear. Record the intended size of figures relative to **frame height** and boats relative to **frame width**. Record both rows of the title, their reading and meaning. Verify rare chữ Nôm with a reliable character table or the user's supplied spelling. A font can confirm glyph coverage, never a reading.

## 3. Generate the unlettered plate

Use Codex's built-in image generation with the full text-free prompt from the plan and the two reference images. Use the references for surface, tonal range and light. Preserve the new scene's own silhouette. Ask for a portrait 3:4 image, no lettering, numbers, rules, logos or watermarks. Work one plate at a time. Open each result to inspect the margins, season, physical support, scale and depth. Resolve a wrong aspect ratio in the composition before typesetting. Keep the source plate.

If image generation is unavailable, supply the plan and reusable prompts and identify the missing plate. If a plate is supplied, use it as directed. The bundled Gemini examples are visual benchmarks. No Gemini credentials or external Antigravity session are required.

## 4. Typeset the title

Place genuine font glyphs with the bundled typesetter. Set `SKILL_DIR` to the folder containing this file. Run from the output directory with actual paths and lettering from the plan. With uv, inline script metadata installs dependencies in an isolated environment.

```sh
uv run "$SKILL_DIR/scripts/typeset_poster.py" \
  --input plate.png --output poster-B.png --mode B \
  --title-line1 '鉤𩵜' --title-line2 '𬁒秋' \
  --en-line1 FISHING --en-line2 'IN AUTUMN' \
  --vertical 'PAPER  /  MEMORY' --study 02 --dash-color '#B83822'
```

For A, use `--mode A`, a thematic side caption, and omit the colour override for charcoal. Use `--no-study` for an unnumbered A. For B choose the actual accent. Use two characters per title row and two short English lines without a slash. Never substitute a lookalike for a missing character. Without uv, use Python 3.10+ in an isolated environment with Pillow, NumPy and fonttools as specified in the script.

## 5. Inspect the finished print

Open the PNG at page size and zoom in on the type. Compare the title box reported by the script with the study for that treatment. Check the reading order, accents, small caps, side label, coloured rule and contact with the paper grain. Measure the figure and key object in the actual image. Correct type on the saved plate so the composition stays intact.

## 6. Ask for an independent visual review

For a full poster, use a separate reviewer subagent when supported and permitted. Give the reviewer the user brief, `PromptPlan.md`, matching studies, a relevant finished benchmark and the new PNG. Ask for a fresh assessment using the guide's five axes, a visual observation per score, and the smallest useful correction. Do not prime the reviewer with previous scores.

Aim for a mean of at least 9.3/10 and at least 9.0 on every axis. These are editorial targets. If needed, update the plan, correct the affected stage and review again, up to two revision rounds. If independent review is unavailable, perform the same checks and clearly label the result as self-reviewed. Never claim an independent pass without one.

Deliver links to the poster and plan, a reading and translation of the title, and the review with any remaining limitation. If the target is missed, identify the draft as such.
