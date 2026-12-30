---
name: paper-notes-poster
description: Create or critique Paper Notes relief posters and 9:16 luminous silk-paper night scenes from a poem, memory or scene, with Xuan paper or scraped plaster, verified chữ Nôm or Hán-Nôm typography and a visual review. Dùng khi tạo hoặc góp ý poster Paper Notes, tranh thơ nổi trên giấy Tuyên hoặc thạch cao và tranh Đêm Màng Tơ nhóm C trên vải tối.
---

# Paper Notes

Respond in the user's language. Follow the six stages below for a finished poster. For a critique, a prompt or typesetting alone, complete only the requested stages. For A/B read [the art guide](references/luat-my-thuat-tong.md) for the eight design principles, reference matrix, design brief and review rubric. The visual examples are in [references/images](references/images/). Resolve paths relative to this file. Keep work in the user's project, outside the installed skill.

## 1. Read the subject closely

Find the detail that gives the scene its meaning. In Nguyễn Khuyến’s *Thu điếu*, “trong veo” calls for visible stones under clear water and “bé tẻo teo” for open water around a distant skiff. Translate mood, scale, light and season into things the viewer can see. Honor the user's exclusions.

Choose the requested treatment(s). Default to one A or B poster for a conventional 3:4 brief. For an A/B comparison create one of each. For C follow the separate workflow below. For a pair, keep the narrative moment and the title consistent.

| Treatment | Material and type |
| --- | --- |
| A · Giấy Tuyên | Warm ivory Xuan paper. Fibres rise into waves, mist or a torn edge. Minh Nguyên Regular, charcoal rule, a descending side caption beside a hairline. The study number is optional. |
| B · Thạch cao | White plaster scraped with a palette knife. Keep scattered pigment next to its source. Minh Nguyên ExtraLight, rule in the accent colour, ascending PAPER / MEMORY, study number at the foot. |
| C · Đêm Màng Tơ | Translucent luminous paper and ivory relief on dark woven linen. Default to four different unlettered 9:16 works unless the user specifies another count. |

### C only · Night scenes

Read [the C guide](references/luat-nhom-c-dem-mang-to.md) for all C work. Keep its rules separate from the A/B instructions below. For mixed requests apply each workflow only to the corresponding images.

1. Pick the indigo and cinnabar palette by default or one of the four alternatives. Use one giant metaphor containing finely carved architecture, 50–71% open dark linen and one tiny figure. Default to an ivory-robed traveller with a vermilion umbrella unless the brief specifies a character.
2. Before drawing, save a shared `PromptPlan.md` in a fresh project output folder. Give each work its own concept, palette, composition, exclusions, scale, reflections, format, lettering choice and full text-free prompt. Derive distinct silhouettes, viewpoints and metaphors from the subject. For four works invent at least three fresh compositions, ideally all four. Never default to the ribbon, droplet, mirror and inverted flock sequence. The ten techniques in section 3 are optional. For the first image open two unrelated material studies from C1–C8, avoiding C3. Borrow texture only. Exclude traditional curved roofs for contemporary subjects unless requested.
3. Use Codex built-in image generation sequentially. Preserve each clean plate. Complete steps 4–6 for each image before generating the next. Use the first independently approved work as the Master Anchor for all subsequent images, optionally adding another approved work from the series. Match linen, paper, architecture, palette and character while changing the composition. Never use a draft as an anchor. If review is unavailable or unsuccessful after the revision limit, disclose it and use the original material studies for remaining works.
4. Skip lettering by default. Only when requested, reserve clear dark space at left, use 9:16 or 3:4, verify the four glyphs and reading as in stage 2 below and follow stage 4 with `--mode C`, `--vertical "SILK  /  NIGHT"` and a rule matching the single accent. Use ivory type blended with linen grain. Example for a lettered work:

```sh
uv run "$SKILL_DIR/scripts/typeset_poster.py" --input night.jpg --output night.png --mode C --title-line1 雲鯨 --title-line2 古鎮 --en-line1 WHALE --en-line2 CITADEL --study 01 --dash-color '#B0452C'
```

5. Inspect every image and measure the figure (3.5–6.3% of height, 4.9–8.4% including umbrella) and sole accent (0.036–0.122% of area). Check vertical alignment of reflections, avoid ghost figures and inspect any optional type.
6. Follow the independent review and delivery procedure in stage 6 below using the C guide’s five axes, matching C studies and all works so far. Score each work separately and check diversity across the set. Revise only affected images. For unlettered work omit title translation. Deliver the whole set and plan.

### A/B only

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

For a full poster or artwork set, use a separate reviewer subagent when supported and permitted. Give the reviewer the user brief, `PromptPlan.md`, matching studies, a relevant finished benchmark if available and the new PNG. Ask for a fresh assessment using the guide's five axes, a visual observation per score, and the smallest useful correction. Do not prime the reviewer with previous scores.

Aim for a mean of at least 9.3/10 and at least 9.0 on every axis. These are editorial targets. If needed, update the plan, correct the affected stage and review again, up to two revision rounds. If independent review is unavailable, perform the same checks and clearly label the result as self-reviewed. Never claim an independent pass without one.

Deliver links to the poster and plan, a reading and translation of the title, and the review with any remaining limitation. If the target is missed, identify the draft as such.
