// The World Today: front page for Sunday 6 December 2026.
// This program draws the page with draw.py (PIL, DejaVu fonts, no network)
// and writes the PNG to /output/entry.png, then checks the gate caps.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const OUT_DIR = "/output";
const OUT_PATH = join(OUT_DIR, "entry.png");

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function pngSize(buf: Buffer): { width: number; height: number } {
  const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 33 || !buf.subarray(0, 8).equals(signature)) {
    fail("entry.png is not a PNG file");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    fail("entry.png has no IHDR chunk");
  }
  return {
    width: buf.readUInt32BE(16),
    height: buf.readUInt32BE(20),
  };
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const drawPy = join(here, "draw.py");
  if (!existsSync(drawPy)) {
    fail(`draw.py not found next to main.ts (${drawPy})`);
  }
  mkdirSync(OUT_DIR, { recursive: true });

  const run = spawnSync("python3", [drawPy, OUT_PATH], {
    stdio: "inherit",
    timeout: 45000,
  });
  if (run.error) {
    fail(`could not run python3: ${run.error.message}`);
  }
  if (run.status !== 0) {
    fail(`draw.py exited with status ${run.status}`);
  }
  if (!existsSync(OUT_PATH)) {
    fail("draw.py finished but /output/entry.png is missing");
  }

  const bytes = statSync(OUT_PATH).size;
  if (bytes > MAX_BYTES) {
    fail(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
  }
  const buf = readFileSync(OUT_PATH);
  // Last 12 bytes are the IEND chunk: length 0, "IEND", then its CRC.
  if (!buf.subarray(buf.length - 12, buf.length - 4).equals(
    Buffer.concat([Buffer.from([0, 0, 0, 0]), Buffer.from("IEND")]),
  )) {
    fail("entry.png does not end with a complete IEND chunk");
  }
  const { width, height } = pngSize(buf);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    fail(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  }
  const sha = createHash("sha256").update(buf).digest("hex");
  console.log(`wrote ${OUT_PATH}: ${width}x${height}, ${bytes} bytes, sha256 ${sha}`);
}

main();
