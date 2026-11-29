// news29 entrypoint: check the bundled picture, then place it where the
// grader expects it. The program is a plain copy, so running it twice
// always writes the same bytes to /output/entry.png.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const MAX_BYTES = 1024 * 1024;

function fail(message) {
  throw new Error(`entry.png: ${message}`);
}

function checkPicture(bytes) {
  if (bytes.length < 24) fail("file is too short to be a PNG");
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes[i] !== PNG_MAGIC[i]) fail("does not start with the PNG signature");
  }
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    fail("no IHDR chunk where a PNG carries one");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    fail(`must be 1024 by 1024 pixels, got ${width} by ${height}`);
  }
  if (bytes.length > MAX_BYTES) {
    fail(`is ${bytes.length} bytes, over the 1 MiB cap`);
  }
  return { width, height };
}

const picture = readFileSync(new URL("./entry.png", import.meta.url));
const { width, height } = checkPicture(picture);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? process.env.OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const target = join(outDir, "entry.png");
copyFileSync(new URL("./entry.png", import.meta.url), target);
console.log(`OK: ${width}x${height} entry.png (${picture.length} bytes) -> ${target}`);
