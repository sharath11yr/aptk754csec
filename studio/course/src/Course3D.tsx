// One lesson (1920x1080) or one reel (1080x1920 when ep.portrait). Beats are grouped by scene; each scene is a 3D set from kit.tsx.
import React, { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, Audio, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { useThree } from "@react-three/fiber";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { SANS } from "./theme";
import { BG, Rig, Studio, makeClock } from "./engine";
import { kitSet } from "./kit";

// Never talk over an empty stage: when nothing is on stage at the start of a scene, its first picture comes at once instead of waiting for its word.
// ep.early adds more: "scene.2" = the first picture of sentence 2 (counted from 0) comes at once.
const openAtOnce = (ep: any, id: string, beats: any[]) => {
  const set = ep.sets[id] || {}, now = (b: any) => (b.cues?.length ? { ...b, cues: [Math.min(b.cues[0], 5), ...b.cues.slice(1)] } : b);
  const start = (o: any) => o.at == null || /^0(\.0)?$/.test(String(o.at)); const bare = set.type === "stage" ? !set.items.some(start) : set.type === "cards";
  return beats.map((b, i) => ((i === 0 && bare) || set.type === "ask" || (ep.early || []).includes(`${id}.${i}`) ? now(b) : b));
};
export const courseTotal = (ep: any) => ep.beats.reduce((s: number, b: any) => s + (b.frames || 90), 0);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// The canvas normally redraws in a loop, so every picture was drawn 4 to 10 times. This draws it exactly once, after everything in it is in place.
const Once: React.FC<{ f: number }> = ({ f }) => { const { gl, scene, camera } = useThree(); React.useLayoutEffect(() => { gl.render(scene, camera); }, [f, gl, scene, camera]); return null; };
export const Course3D: React.FC<{ ep: any; bare?: boolean }> = ({ ep, bare }) => {
  const f = useCurrentFrame(); const { width, height } = useVideoConfig(); const P = height > width;
  const [ready, setReady] = useState(false); const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all([...[500, 600, 700].map((w) => `${w} 96px Inter`), '500 96px "JetBrains Mono"'].map((x) => document.fonts.load(x))).then(() => { setReady(true); continueRender(h); }); }, [h]);
  const { scenes, starts, total } = useMemo(() => {
    const scenes: { id: string; title: string; beats: any[]; from: number; dur: number }[] = []; let at = 0; const starts: number[] = [];
    for (const b of ep.beats) { starts.push(at); let s = scenes[scenes.length - 1]; if (!s || s.id !== b.scene) { s = { id: b.scene, title: ep.chapters?.[b.scene] || "", beats: [], from: at, dur: 0 }; scenes.push(s); } s.beats.push(b); s.dur += b.frames; at += b.frames; }
    for (const s of scenes) s.beats = openAtOnce(ep, s.id, s.beats);
    return { scenes, starts, total: at };
  }, [ep]);
  const si = Math.max(0, scenes.findIndex((s) => f < s.from + s.dur)), sc = scenes[si], sf = f - sc.from;
  const Set = useMemo(() => kitSet(ep.sets[sc.id], P), [sc.id]);
  const T = makeClock(sc.beats, sf), beat = sc.beats[T.b];
  const cut = Math.max(interpolate(sf, [0, 9], [si === 0 ? 0 : 1, 0], clamp), interpolate(sf, [sc.dur - 9, sc.dur - 1], [0, 1], clamp));
  const cp = interpolate(T.bf, [8, 20], [0, 1], clamp);
  return <AbsoluteFill style={{ background: BG, fontFamily: SANS }}>
    {ready && <ThreeCanvas key={sc.id} frameloop="never" width={width} height={height} shadows={{ type: THREE.PCFSoftShadowMap } as any} camera={{ fov: 38, near: 0.1, far: 160 }} gl={{ antialias: true, toneMapping: THREE.NeutralToneMapping, toneMappingExposure: 1.15 } as any}>
      <Studio far={P} floor={Set.floor} acc={Set.acc} /><Rig keys={Set.cam} T={T} /><Set.C T={T} /><Once f={f} />
    </ThreeCanvas>}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 60%, rgba(3,5,8,.5) 100%)" }} />
    <AbsoluteFill style={{ background: BG, opacity: cut }} />
    {!bare && <>
    {sc.title && <div style={P ? { position: "absolute", left: 90, right: 90, top: sc.id === "hook" ? 180 : 210, textAlign: "center", color: sc.id === "hook" ? "#ffc25c" : "#eef2f7", fontSize: sc.id === "hook" ? 84 : 58, fontWeight: 700, lineHeight: 1.18, ...(ep.sets[sc.id].type === "act" ? { color: "#fff", textShadow: "0 3px 14px rgba(0,0,0,.55)" } : {}) } : { position: "absolute", left: 64, top: 46, display: "flex", alignItems: "center", gap: 16, color: "#dfe9f8", fontSize: 28, fontWeight: 500 }}>
      {!P && <span style={{ width: 8, height: 34, borderRadius: 4, background: Set.acc }} />}{sc.title}</div>}
    <div style={P ? { position: "absolute", left: 0, right: 0, top: 130, textAlign: "center", color: "#a9bbd6", fontSize: 30, fontWeight: 700, letterSpacing: 4, ...(ep.sets[sc.id].type === "act" ? { color: "rgba(255,255,255,.82)", textShadow: "0 2px 10px rgba(0,0,0,.45)" } : {}) } : { position: "absolute", right: 64, top: 50, color: "#a9bbd6", fontSize: 26, fontWeight: 700, letterSpacing: 3 }}>GETYR CYBERSEC</div>
    {beat.cap && <div style={{ position: "absolute", left: 0, right: 0, bottom: P ? 340 : 58, display: "flex", justifyContent: "center", opacity: cp * (1 - cut), transform: `translateY(${(1 - cp) * 16}px)` }}>
      <div style={{ background: "rgba(16,21,29,.92)", color: "#eef2f7", borderRadius: 8, padding: P ? "20px 34px" : "16px 34px", fontSize: P ? 44 : 36, lineHeight: 1.25, fontWeight: 500, border: "1px solid rgba(255,255,255,.10)", borderLeft: `4px solid ${Set.acc}`, maxWidth: "84%", textAlign: "center" }}>{beat.cap}</div></div>}
    <div style={{ position: "absolute", left: 0, bottom: 0, height: P ? 8 : 4, width: `${(100 * f) / Math.max(1, total)}%`, background: Set.acc }} />
    </>}
    {ep.beats.map((b: any, i: number) => b.audio && <Sequence key={i} from={starts[i]} durationInFrames={b.frames}><Audio src={staticFile(`audio/${b.audio}`)} /></Sequence>)}
  </AbsoluteFill>;
};

// thumbnail: one moment of the lesson with two strong lines on top. t = {lines, n}
export const CourseThumb: React.FC<{ ep: any; t: any }> = ({ ep, t }) => <AbsoluteFill style={{ background: BG }}>
  <AbsoluteFill style={{ transform: "translateY(150px) scale(1.04)" }}><Course3D ep={ep} bare /></AbsoluteFill>
  <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,11,16,.97) 0%, rgba(8,11,16,.9) 34%, rgba(8,11,16,0) 56%)" }} />
  <div style={{ position: "absolute", left: 80, right: 80, top: 56, fontFamily: SANS, fontWeight: 700, fontSize: t.size || Math.round(Math.min(178, 1220 / (0.62 * t.lines[0].length), 1720 / (0.6 * t.lines[1].length))), lineHeight: 1.04, letterSpacing: -4, textAlign: "center" }}><div style={{ color: "#f4f7fb" }}>{t.lines[0]}</div><div style={{ color: "#f2b24a" }}>{t.lines[1]}</div></div>
  <div style={{ position: "absolute", left: 44, top: 44, fontFamily: SANS, fontWeight: 700, fontSize: 46, color: "#0b0f15", background: "#4fd6a8", borderRadius: 12, padding: "8px 28px" }}>{t.badge || "LINUX"} {t.n}</div>
</AbsoluteFill>;
