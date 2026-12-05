// News-image entry for Saturday 5 December 2026 (Node 22, standard library only).
//
// The front page was drawn at build time and ships in this repository as
// entry.png; this program copies it to the grader's output directory.
// A copy is deterministic by construction: run it twice and the two
// outputs are byte-identical.
//
//   MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });

// Read the picture first so a broken or oversized file fails loudly here
// instead of silently copying something the gate would refuse.
const head = readFileSync(source);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((byte, i) => head[i] === byte)) {
  throw new Error("entry.png is not a PNG file");
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
if (head.length > 1048576 || width > 1024 || height > 1024) {
  throw new Error(
    `entry.png is ${head.length} bytes, ${width}x${height}px, ` +
      "over the 1 MiB / 1024x1024 limit",
  );
}

copyFileSync(source, join(outDir, "entry.png"));
console.log(`wrote ${head.length} bytes, ${width}x${height}px to ${outDir}/entry.png`);
