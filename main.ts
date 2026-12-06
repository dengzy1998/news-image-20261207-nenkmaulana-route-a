// news-image-20261206 route A — entrypoint for make.fun.
// Copies the pre-rendered ./entry.png into $MAKEFUN_OUTPUT_DIR
// (default /output) as entry.png, after validating that it is a
// PNG no larger than 1024x1024 and no larger than 1048576 bytes.
// Node 22, standard library only. Exits non-zero on any failure.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SOURCE = "./entry.png";
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const TARGET = join(OUT_DIR, "entry.png");
const MAX_EDGE = 1024;
const MAX_SIZE = 1048576;
const PNG_MAGIC = "89504e470d0a1a0a";

function die(message: string): never {
  console.error(`entrypoint: ${message}`);
  process.exit(1);
}

let bytes: Buffer;
try {
  bytes = readFileSync(SOURCE);
} catch {
  die(`cannot read ${SOURCE} — render it first with python3 render.py`);
}

if (bytes.length < 8 || bytes.subarray(0, 8).toString("hex") !== PNG_MAGIC) {
  die(`${SOURCE} is not a PNG file`);
}
// PNG header: width is the big-endian uint32 at offset 16,
// height the one at offset 20.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_EDGE || height > MAX_EDGE) {
  die(`image is ${width}x${height}, larger than ${MAX_EDGE}x${MAX_EDGE}`);
}
if (bytes.length > MAX_SIZE) {
  die(`image is ${bytes.length} bytes, larger than ${MAX_SIZE}`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);
if (statSync(TARGET).size !== bytes.length) {
  die(`copied ${TARGET} has the wrong size`);
}
console.log(
  `entrypoint: copied ${SOURCE} (${bytes.length} bytes, ${width}x${height}) -> ${TARGET}`,
);
