import { copyFileSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const JPEG_MAGIC = Buffer.from([0xff, 0xd8, 0xff]);

function scriptDir(): string {
  return dirname(fileURLToPath(import.meta.url));
}

function isImage(buf: Buffer): boolean {
  return buf.subarray(0, 8).equals(PNG_MAGIC) || buf.subarray(0, 3).equals(JPEG_MAGIC);
}

function pngDimensions(buf: Buffer): { width: number; height: number } | null {
  if (!buf.subarray(0, 8).equals(PNG_MAGIC) || buf.length < 24) return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function main(): void {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const source = join(scriptDir(), "entry.png");
  const bytes = readFileSync(source);
  if (!isImage(bytes)) {
    throw new Error(`entry.png is not a PNG or JPEG image (first bytes: ${bytes.subarray(0, 8).toString("hex")})`);
  }
  if (bytes.length > MAX_BYTES) {
    throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
  }
  const dims = pngDimensions(bytes);
  if (dims) {
    if (dims.width !== 1024 || dims.height !== 1024) {
      throw new Error(`entry.png is ${dims.width}x${dims.height}, expected 1024x1024`);
    }
    console.log(`source entry.png: ${dims.width}x${dims.height}, ${bytes.length} bytes`);
  }
  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  copyFileSync(source, target);
  const written = readFileSync(target);
  if (!written.equals(bytes)) {
    throw new Error("verification failed: output bytes differ from entry.png");
  }
  console.log(`wrote ${target} (${written.length} bytes, verified byte-for-byte)`);
}

main();
