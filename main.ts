// World News — 27 November 2026.
// Entry program: validate entry.png and place a copy at the output path.
// Runs on Node 22 with the standard library only; no network, no dependencies.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function fail(message: string): never {
  throw new Error(`news-image-20261127: ${message}`);
}

const entryDir = dirname(fileURLToPath(import.meta.url));
const entryPath = resolve(entryDir, "entry.png");
if (!existsSync(entryPath)) fail(`missing ${entryPath}`);

const image = readFileSync(entryPath);
for (let i = 0; i < PNG_MAGIC.length; i++) {
  if (image[i] !== PNG_MAGIC[i]) fail("entry.png does not start with the PNG signature");
}
const ihdrTag = image.subarray(12, 16).toString("ascii");
if (ihdrTag !== "IHDR") fail("entry.png has no IHDR chunk");
const width = image.readUInt32BE(16);
const height = image.readUInt32BE(20);
if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
  fail(`entry.png must be 1024x1024, found ${width}x${height}`);
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outputDir, { recursive: true });
const outputPath = resolve(outputDir, "entry.png");
writeFileSync(outputPath, image);
console.log(`news-image-20261127: wrote ${outputPath} (${image.length} bytes)`);
