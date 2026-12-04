// news-image-20261204 entry (Node 22, standard library only).
// The program copies the front page drawn for Friday 4 December 2026
// (entry.png, beside this file) to /output/entry.png. The image is the
// entry; this file only moves its bytes, unchanged, and checks the gate's
// size limits first so a local run fails loudly instead of silently.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST = join(OUT_DIR, 'entry.png');

const bytes = readFileSync(SRC);

// A PNG starts with its 8-byte signature and carries its size in the IHDR
// chunk (width at bytes 16-19, height at 20-23, big-endian).
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_SIG.every((v, i) => bytes[i] === v);
if (!isPng) {
  console.error('entry.png is not a PNG (bad signature)');
  process.exit(1);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
const problems = [];
if (bytes.length > 1048576) problems.push(`entry.png is ${bytes.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024) problems.push(`entry.png is ${width}x${height} pixels (max 1024x1024)`);
if (problems.length > 0) {
  for (const p of problems) console.error(p);
  process.exit(1);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);
console.log(`copied entry.png (${bytes.length} bytes, ${width}x${height}) to ${DEST}`);
