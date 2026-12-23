// Thumbnail of a lesson: node course_thumb.mjs <props.json> <out.jpg>   (picture: yt.thumb = {items, lines} or, from the lesson itself, in the lesson file: scene, beat inside the scene, at 0..1, lines)
import { bundle } from "@remotion/bundler"; import { renderStill, selectComposition } from "@remotion/renderer"; import fs from "fs";
const [props, out] = process.argv.slice(2), real = JSON.parse(fs.readFileSync(props)).ep, h = real.yt.thumb; if (!h) { console.log("no thumbnail for", real.id); process.exit(0); }
// yt.thumb.items: a picture made only for the thumbnail
const ep = h.items ? { ...real, early: [], chapters: { t: "" }, sets: { t: { type: "stage", acc: h.acc || "green", items: h.items } }, beats: [{ scene: "t", say: "", cues: [], frames: 100 }] } : real;
const PW = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell", idx = ep.beats.map((b, i) => [b, i]).filter(([b]) => b.scene === (h.items ? "t" : h.scene)).map(([, i]) => i), k = idx[h.beat ?? idx.length - 1]; if (k === undefined) throw new Error(`no scene ${h.scene}`);
const frame = ep.beats.slice(0, k).reduce((s, b) => s + b.frames, 0) + Math.round(ep.beats[k].frames * (h.at ?? 0.9));
const inputProps = { ep, t: { ...h, n: Number(ep.id.replace(/\D/g, "")) } }, o = { chromiumOptions: { gl: process.env.GL || "swangle" }, timeoutInMilliseconds: 180000, browserExecutable: process.env.BROWSER || (fs.existsSync(PW) ? PW : undefined) };
const serveUrl = await bundle({ entryPoint: "src/index.ts" }), composition = await selectComposition({ serveUrl, id: "CourseThumb", inputProps, ...o });
await renderStill({ composition, serveUrl, frame, inputProps, output: out, imageFormat: "jpeg", jpegQuality: 90, scale: 2 / 3, ...o }); console.log("thumbnail", out, fs.statSync(out).size); process.exit(0);
