// Sunday 6 December 2026 — world news in one image.
// The finished 1024x1024 PNG is shipped beside this program and copied to the
// harness output directory. Paths are resolved from import.meta.url, never cwd.

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1_048_576;
const MAX_DIM = 1024;

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const bytes = readFileSync(source);
const size = pictureSize(bytes);
const problems: string[] = [];
if (bytes.length > MAX_BYTES) problems.push(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
if (!size) problems.push('entry.png is not a PNG or JPEG with a readable size');
else if (size.width > MAX_DIM || size.height > MAX_DIM) {
  problems.push(`entry.png is ${size.width}x${size.height} (max ${MAX_DIM}x${MAX_DIM})`);
} else if (size.width < 1 || size.height < 1) {
  problems.push(`entry.png is ${size.width}x${size.height} (min 1x1)`);
}
if (problems.length) {
  for (const line of problems) console.error(`main.ts: ${line}`);
  process.exit(1);
}
console.log(`copied ${statSync(source).size} bytes -> ${target} (${size!.width}x${size!.height})`);

/** A PNG's or JPEG's width and height in pixels from its first bytes. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const png = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && png.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
