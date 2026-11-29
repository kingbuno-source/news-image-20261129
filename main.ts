#!/usr/bin/env node
// Runner for the Sunday 29 November 2026 front page.
// Copies entry.png (drawn by build_frontpage.py) to the output directory
// byte for byte, so every run writes the same bytes. Node 22, stdlib only.

import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const ENTRY = new URL("./entry.png", import.meta.url).pathname;

function fail(message) {
  console.error(message);
  process.exit(1);
}

if (!existsSync(ENTRY)) {
  fail(`entry.png not found next to main.ts (${ENTRY})`);
}
const expected = readFileSync(ENTRY);
if (expected.length === 0) {
  fail("entry.png is empty");
}
// PNG magic bytes: 89 50 4E 47 0D 0A 1A 0A -- refuse a non-PNG input outright.
if (expected.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  fail("entry.png is not a PNG file");
}
mkdirSync(OUT_DIR, { recursive: true });
const outPath = join(OUT_DIR, "entry.png");
writeFileSync(outPath, expected);
const written = readFileSync(outPath);
if (!written.equals(expected)) {
  fail("written bytes do not match entry.png");
}
const size = statSync(outPath).size;
console.log(`wrote ${outPath} (${size} bytes)`);
