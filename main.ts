// news29 — copies entry.png to /output/entry.png after validating it is
// a 1024x1024 PNG. Deterministic: the output bytes are a plain copy.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir =
  process.env.MAKEFUN_OUTPUT_DIR || process.env.OUTPUT_DIR || "/output";
const dest = join(outDir, "entry.png");

const buf = readFileSync(src);

// PNG signature: 89 50 4E 47 0D 0A 1A 0A
const sig = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(sig)) {
  throw new Error("entry.png is not a PNG file (bad signature)");
}
// IHDR chunk: bytes 16-19 = width, 20-23 = height (big-endian uint32)
if (buf.toString("ascii", 12, 16) !== "IHDR") {
  throw new Error("entry.png has no IHDR chunk where expected");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png must be 1024x1024, got ${width}x${height}`);
}
// The bounty caps the image at 1 MiB.
if (buf.length > 1024 * 1024) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB limit`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.log(`OK: copied ${width}x${height} entry.png (${buf.length} bytes) to ${dest}`);
