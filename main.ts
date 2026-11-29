// entry-news-image-20261129 — "The World in One Day", Sunday 29 November 2026.
// The image is drawn by draw.py (PIL) and stored as entry.png next to
// this file. This program's only job is to copy it to the output
// directory the harness reads: $MAKEFUN_OUTPUT_DIR, default /output.
// It needs no network and no arguments.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts: ${source}`);
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log("wrote", join(outDir, "entry.png"));
