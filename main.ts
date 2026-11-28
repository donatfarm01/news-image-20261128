// news-image-20261128 — entry program.
//
// Writes the finished front-page image (entry.png, shipped in this
// repository) to /output/entry.png. The program does no network access
// and is fully deterministic: it copies fixed bytes, so two runs write
// byte-identical output.
//
// Usage:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// Without MAKEFUN_OUTPUT_DIR the output goes to /output/entry.png.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576; // 1 MiB
const MAX_DIMENSION = 1024;

const repoDir = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(repoDir, "entry.png");

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outputPath = join(outputDir, "entry.png");

function sha256(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

function checkPng(bytes: Buffer): { width: number; height: number } {
  const magic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (bytes.length < 33 || !bytes.subarray(0, 8).equals(magic)) {
    throw new Error("entry.png is not a PNG file");
  }
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk where one is expected");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_DIMENSION || height > MAX_DIMENSION) {
    throw new Error(`image is ${width}x${height}, over the 1024x1024 limit`);
  }
  // The file must be a whole PNG: it ends with the IEND chunk
  // (4 zero length bytes, "IEND", CRC 0xAE426082).
  const tail = bytes.subarray(bytes.length - 12);
  const iendCrc = Buffer.from([0xae, 0x42, 0x60, 0x82]);
  if (
    tail.readUInt32BE(0) !== 0 ||
    tail.toString("ascii", 4, 8) !== "IEND" ||
    !tail.subarray(8, 12).equals(iendCrc)
  ) {
    throw new Error("entry.png is truncated: no IEND chunk at the end");
  }
  return { width, height };
}

const bytes = readFileSync(sourcePath);
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
const { width, height } = checkPng(bytes);

mkdirSync(outputDir, { recursive: true });
copyFileSync(sourcePath, outputPath);

const written = readFileSync(outputPath);
if (!written.equals(bytes)) {
  throw new Error("written output differs from the shipped image");
}

console.log(`wrote ${outputPath}`);
console.log(`size: ${written.length} bytes, ${width}x${height}`);
console.log(`sha256: ${sha256(written)}`);
