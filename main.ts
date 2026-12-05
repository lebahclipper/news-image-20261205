// The World in One Day — Saturday 5 December 2026. Entry program.
//
// `entry.png` is the finished picture for this entry: a 1024x1024
// illustrated front page summing up Saturday 5 December 2026 — masthead,
// Saturday-in-numbers strip, three lead stories, ten more numbered 4-13,
// a world map, sixteen briefs and a date check. This program does not
// draw anything; it only carries that bundled picture to the grader's
// output slot, after checking the picture still fits the competition's
// limits (no more than 1 MiB, no edge longer than 1024 px). Two runs
// therefore write the same bytes twice.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const IMAGE = "entry.png";
const BYTE_CAP = 1_048_576;
const EDGE_CAP = 1024;

const bytes = readFileSync(new URL(`./${IMAGE}`, import.meta.url));
const problems = checkImage(bytes);
if (problems.length > 0) {
  for (const problem of problems) console.error(`entry: ${problem}`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, IMAGE);
writeFileSync(dest, bytes);
const dims = readDimensions(bytes);
console.log(
  `wrote ${dest} (${bytes.length} bytes` +
    (dims ? `, ${dims.width}x${dims.height}` : "") +
    `)`,
);

/** Every rule the bundled picture has to satisfy, as plain strings. */
function checkImage(buf: Buffer): string[] {
  const found: string[] = [];
  if (buf.length > BYTE_CAP) {
    found.push(`${IMAGE} is ${buf.length} bytes, over the ${BYTE_CAP} cap`);
  }
  const dims = readDimensions(buf);
  if (dims === null) {
    found.push(`${IMAGE} opens as neither PNG nor JPEG`);
  } else if (dims.width > EDGE_CAP || dims.height > EDGE_CAP) {
    found.push(
      `${IMAGE} is ${dims.width}x${dims.height}, over ${EDGE_CAP}x${EDGE_CAP}`,
    );
  }
  return found;
}

/**
 * Width and height of a PNG (its IHDR chunk) or a JPEG (its first
 * start-of-frame segment), or null when the buffer is neither format.
 */
function readDimensions(
  buf: Buffer,
): { width: number; height: number } | null {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (pngMagic.every((byte, i) => buf[i] === byte)) {
    if (buf.length < 24 || buf.toString("ascii", 12, 16) !== "IHDR") {
      return null;
    }
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  }
  if (buf.length < 3 || buf[0] !== 0xff || buf[1] !== 0xd8 || buf[2] !== 0xff) {
    return null;
  }
  // Walk the JPEG markers until a frame header gives the size.
  let at = 2;
  while (at + 9 <= buf.length && buf[at] === 0xff) {
    const marker = buf[at + 1]!;
    if (marker === 0xff) {
      at += 1;
      continue;
    }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) {
      at += 2;
      continue;
    }
    if (marker === 0xd9 || marker === 0xda) return null;
    if (
      marker >= 0xc0 &&
      marker <= 0xcf &&
      marker !== 0xc4 &&
      marker !== 0xc8 &&
      marker !== 0xcc
    ) {
      return { width: buf.readUInt16BE(at + 7), height: buf.readUInt16BE(at + 5) };
    }
    at += 2 + buf.readUInt16BE(at + 2);
  }
  return null;
}
