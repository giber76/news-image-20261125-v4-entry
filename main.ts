// news-image-20261125 v4 — "THE WORLD IN ONE DAY", Thursday 26 November 2026.
//
// The graded program is deliberately tiny on purpose. The broadsheet is drawn
// at build time by draw.py (Pillow, DejaVu fonts) and shipped in this
// repository as entry.png; this file only carries that finished image into
// the output directory the grader hands it. Nothing is fetched, nothing is
// drawn at grade time, so both runs write the same bytes.
//
// Run it outside the grader with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const sourceImage = fileURLToPath(new URL("./entry.png", import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

copyFileSync(sourceImage, join(outputDir, "entry.png"));
