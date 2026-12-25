// Real objects for the Cyber lessons, built from solids: laptop with a live terminal, phone, server rack, old computers, Mars helicopter.
import React, { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { BIN, Ball, Box, DEC, Lbl, V3, WHITE, mix, pop } from "./engine";
const range = (n: number) => Array.from({ length: n }, (_, i) => i);
export const Cyl: React.FC<{ pos?: V3; r: number; h: number; color?: string; rot?: V3; metal?: number; rough?: number; glow?: number; r2?: number; seg?: number }> = ({ pos, r, r2, h, color = "#8b95a3", rot, metal = 0.6, rough = 0.35, glow = 0, seg = 40 }) =>
  <mesh position={pos} rotation={rot} castShadow receiveShadow><cylinderGeometry args={[r2 ?? r, r, h, seg]} /><meshStandardMaterial color={color} emissive={color} emissiveIntensity={glow} metalness={metal} roughness={rough} /></mesh>;

// a screen we can draw on, frame by frame
export const useScreen = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => {
  const m = useMemo(() => { const c = document.createElement("canvas"); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return { c, t, mat: new THREE.MeshBasicMaterial({ map: t, toneMapped: false, fog: false }) }; }, [w, h]);
  const g = m.c.getContext("2d")!; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, w, h); draw(g); m.t.needsUpdate = true; return m.mat;
};
const MONO = `"JetBrains Mono", monospace`;
// one terminal line: {t, at, type?: typed letter by letter, p?: prompt before it, color?, until?}
export type TLine = { t: string; f0: number; type?: boolean; p?: string; color?: string; f1?: number; hl?: number };
export const typed = (l: TLine, f: number, cps = 2.4) => (f < l.f0 ? -1 : l.type ? Math.min(l.t.length, Math.floor((f - l.f0) / cps)) : l.t.length);
const drawTerm = (g: CanvasRenderingContext2D, lines: TLine[], f: number, title: string, fs: number) => {
  g.fillStyle = "#0a0f16"; g.fillRect(0, 0, 1280, 800); g.fillStyle = "#18212d"; g.fillRect(0, 0, 1280, 64);
  ["#e0605a", "#e0b050", "#58b368"].forEach((c, i) => { g.fillStyle = c; g.beginPath(); g.arc(40 + i * 38, 32, 11, 0, 7); g.fill(); });
  g.fillStyle = "#9fb0c4"; g.font = `600 28px Inter`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(title, 640, 33); g.textAlign = "left"; g.textBaseline = "alphabetic";
  let y = 64 + fs * 1.45; let last: [number, number] | null = null;
  for (const l of lines) { if (f < l.f0 || (l.f1 && f >= l.f1)) continue; const n = typed(l, f); g.font = `500 ${fs}px ${MONO}`; let x = 36;
    if (l.p) { g.fillStyle = BIN; g.fillText(l.p, x, y); x += g.measureText(l.p + " ").width; }
    const s = l.t.slice(0, Math.max(0, n)); const hl = l.hl && f >= l.hl; if (hl) { g.fillStyle = "rgba(242,178,74,.22)"; g.fillRect(x - 8, y - fs * 0.98, g.measureText(s).width + 16, fs * 1.32); }
    g.fillStyle = hl ? DEC : l.color || "#e8eef6"; g.fillText(s, x, y); last = [x + g.measureText(s).width, y]; if (!l.p) last = null; y += fs * 1.5; }
  // a real terminal shows its prompt as soon as it is open, long before somebody types
  const l0 = lines[0]; if (l0 && l0.p && f < l0.f0 && lines.every((l) => f < l.f0)) { g.font = `500 ${fs}px ${MONO}`; g.fillStyle = BIN; g.fillText(l0.p, 36, y); last = [36 + g.measureText(l0.p + " ").width, y];
    if (l0.f0 - f > 6) { g.save(); g.globalAlpha = Math.min(1, (l0.f0 - f - 6) / 10); g.font = `700 300px ${MONO}`; g.textAlign = "center"; g.fillText(">_", 640, 540); g.restore(); } }  // a waiting terminal is not a black screen
  if (last && f % 30 < 18) { g.fillStyle = "#dfe9f8"; g.fillRect(last[0] + 5, last[1] - fs * 0.8, fs * 0.55, fs); }
};
const ROWS = ["1234567890-", "qwertyuiop", "asdfghjkl;", "zxcvbnm,./"];
export const Laptop: React.FC<{ pos?: V3; rot?: V3; s?: number; lines: TLine[]; f: number; title?: string; fs?: number }> = ({ pos, rot, s = 1, lines, f, title = "Terminal", fs = 46 }) => {
  const mat = useScreen(1280, 800, (g) => drawTerm(g, lines, f, title, fs));
  let key = ""; for (const l of lines) if (l.type && f >= l.f0) { const n = typed(l, f); if (n < l.t.length) key = (l.t[n] || "").toLowerCase(); else if (f < l.f0 + l.t.length * 2.4 + 12) key = "enter"; }
  if (s <= 0.001) return null;
  return <group position={pos} rotation={rot} scale={s}>
    <group position={[0, 0.12, -1.35]} rotation={[-0.16, 0, 0]}><Box size={[7.3, 4.75, 0.16]} pos={[0, 2.42, -0.06]} color="#2a323d" metal={0.75} rough={0.32} r={0.08} /><mesh position={[0, 2.45, 0.03]} material={mat}><planeGeometry args={[6.96, 4.35]} /></mesh></group>
    <Box size={[7.3, 0.2, 4.2]} pos={[0, 0, 0.8]} color="#39434f" metal={0.75} rough={0.34} r={0.08} />
    {ROWS.map((r, q) => r.split("").map((c, i) => { const on = c === key; return <Box key={q + c} size={[0.48, 0.1, 0.46]} pos={[(i - 5) * 0.56 + q * 0.14, on ? 0.1 : 0.14, -0.62 + q * 0.54]} color={on ? DEC : "#141a22"} glow={on ? 0.8 : 0} r={0.04} rough={0.6} />; }))}
    <Box size={[0.7, 0.1, 0.46]} pos={[3.05, key === "enter" ? 0.1 : 0.14, 0.46]} color={key === "enter" ? DEC : "#1d2530"} glow={key === "enter" ? 0.8 : 0} r={0.04} /><Box size={[2.8, 0.1, 0.42]} pos={[-0.2, key === " " ? 0.1 : 0.14, 1.52]} color={key === " " ? DEC : "#141a22"} glow={key === " " ? 0.8 : 0} r={0.04} />
    <Box size={[2.0, 0.03, 0.85]} pos={[-0.2, 0.11, 2.32]} color="#2c3540" metal={0.6} r={0.01} />
  </group>;
};

export const Phone: React.FC<{ pos?: V3; rot?: V3; s?: number; app?: string; on?: number }> = ({ pos, rot, s = 1, app, on = 0 }) => {
  const mat = useScreen(540, 1080, (g) => { const G = g.createLinearGradient(0, 0, 540, 1080); G.addColorStop(0, "#14243c"); G.addColorStop(1, "#1f3d4d"); g.fillStyle = G; g.fillRect(0, 0, 540, 1080); g.fillStyle = "#eef2f7"; g.font = "600 92px Inter"; g.textAlign = "center"; g.fillText("10:24", 270, 230);
    const cs = ["#f2b24a", "#4fd6a8", "#58a6ff", "#a98bfa", "#f2606a", "#dfe6ee", "#3fa7c9", "#e58a4a", "#7dc36b"]; cs.forEach((c, i) => { const x = 78 + (i % 3) * 142, y = 420 + Math.floor(i / 3) * 170; g.fillStyle = c; g.beginPath(); (g as any).roundRect(x, y, 100, 100, 26); g.fill(); });
    if (on > 0) { g.globalAlpha = on; g.fillStyle = "#0b0f15"; g.fillRect(0, 0, 540, 1080); const S = g.createLinearGradient(0, 180, 0, 820); S.addColorStop(0, "#7fb8e8"); S.addColorStop(0.55, "#f3cf9a"); S.addColorStop(0.56, "#3d6b4f"); S.addColorStop(1, "#20402f"); g.fillStyle = S; g.fillRect(0, 170, 540, 660); g.fillStyle = "#fff1c9"; g.beginPath(); g.arc(370, 450, 52, 0, 7); g.fill(); g.strokeStyle = "#eef2f7"; g.lineWidth = 9; g.beginPath(); g.arc(270, 945, 58, 0, 7); g.stroke(); g.fillStyle = "#eef2f7"; g.beginPath(); g.arc(270, 945, 44, 0, 7); g.fill(); g.globalAlpha = 1; } });
  return s <= 0.001 ? null : <group position={pos} rotation={rot} scale={s}><Box size={[2.3, 4.5, 0.24]} color="#222a34" metal={0.8} rough={0.28} r={0.11} /><mesh position={[0, 0, 0.126]} material={mat}><planeGeometry args={[2.1, 4.2]} /></mesh><Box size={[0.5, 0.09, 0.02]} pos={[0, 1.97, 0.135]} color="#05070a" r={0.009} />{app && on < 0.5 && <Lbl t={app} pos={[0, -2.75, 0.2]} h={0.5} />}</group>;
};

// many equal small parts drawn in one step. A rack has 42 slots and 21 lights: drawn one by one, a room of eight racks stopped the render machines.
const Many: React.FC<{ geo: THREE.BufferGeometry; mat: THREE.Material; at: V3[]; colors?: string[] }> = ({ geo, mat, at, colors }) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  useLayoutEffect(() => { const m = ref.current; if (!m) return; const M = new THREE.Matrix4(), C = new THREE.Color(); at.forEach((p, i) => { m.setMatrixAt(i, M.makeTranslation(p[0], p[1], p[2])); if (colors) m.setColorAt(i, C.set(colors[i]).multiplyScalar(1.5)); }); m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; });
  return <instancedMesh ref={ref} args={[geo, mat, at.length]} castShadow receiveShadow frustumCulled={false} />;
};
const RACK = { tray: new RoundedBoxGeometry(2.62, 0.52, 0.12, 3, 0.03), slot: new RoundedBoxGeometry(0.23, 0.36, 0.05, 2, 0.02), led: new THREE.SphereGeometry(0.045, 12, 8),
  trayM: new THREE.MeshStandardMaterial({ color: "#566474", metalness: 0.55, roughness: 0.42 }), slotM: new THREE.MeshStandardMaterial({ color: "#0d1218", metalness: 0.1, roughness: 0.4 }), ledM: new THREE.MeshBasicMaterial({ toneMapped: false }) };
export const Rack: React.FC<{ pos?: V3; rot?: V3; s?: number; f: number; n?: number }> = ({ pos, rot, s = 1, f, n = 7 }) => {
  if (s <= 0.001) return null; const ys = range(n).map((i) => (i - (n - 1) / 2) * 0.62), on = (i: number, k: number) => (Math.floor(f / (7 + ((i * 3 + k) % 5))) + i + k) % 3;
  return <group position={pos} rotation={rot} scale={s}><Box size={[2.9, n * 0.62 + 0.4, 2.2]} pos={[0, 0, -0.25]} color="#3a4654" metal={0.55} rough={0.45} r={0.06} />
    <Many geo={RACK.tray} mat={RACK.trayM} at={ys.map((y) => [0, y, 0.87] as V3)} />
    <Many geo={RACK.slot} mat={RACK.slotM} at={ys.flatMap((y) => range(6).map((k) => [-1.05 + k * 0.27, y, 0.94] as V3))} />
    <Many geo={RACK.led} mat={RACK.ledM} at={ys.flatMap((y) => [0, 1, 2].map((k) => [0.75 + k * 0.17, y, 0.96] as V3))} colors={ys.flatMap((_, i) => [0, 1, 2].map((k) => (on(i, k) ? BIN : "#0e2c24")))} /></group>;
};

export const Heli: React.FC<{ pos?: V3; rot?: V3; s?: number; f: number }> = ({ pos, rot, s = 1, f }) => s <= 0.001 ? null : <group position={pos} rotation={rot} scale={s}>
  <Box size={[0.95, 0.85, 0.95]} color="#c9a24e" metal={0.75} rough={0.35} r={0.06} /><Ball r={0.13} pos={[0.2, -0.12, 0.48]} color="#0a0d12" /><Ball r={0.08} pos={[-0.2, 0.1, 0.48]} color="#0a0d12" />
  <Cyl r={0.07} h={1.9} pos={[0, 1.3, 0]} color="#3b434e" />{[1.15, 1.6].map((y, k) => <group key={y} position={[0, y, 0]} rotation={[0, (k ? -1 : 1) * f * 0.42 + k, 0]}>{[0, 1].map((q) => <group key={q} rotation={[0, q * Math.PI, 0]}><Box size={[2.0, 0.035, 0.24]} pos={[1.1, 0, 0]} rot={[0.12, 0, 0]} color="#20262e" metal={0.3} rough={0.5} r={0.015} /></group>)}</group>)}
  <Box size={[1.05, 0.05, 0.6]} pos={[0, 2.28, 0]} color="#22406e" metal={0.5} r={0.02} />
  {[0, 1, 2, 3].map((k) => { const a = Math.PI / 4 + (k * Math.PI) / 2; return <group key={k} rotation={[0, a, 0]}><Cyl r={0.035} h={1.75} pos={[0.95, -0.72, 0]} rot={[0, 0, 0.85]} color="#2c333d" /><Ball r={0.08} pos={[1.6, -1.3, 0]} color="#5b6675" /></group>; })}
</group>;

// the room-sized machines of the 1960s: cabinets, tape reels, and a printing terminal (no screen yet)
export const PDP: React.FC<{ pos?: V3; s?: number; f: number }> = ({ pos, s = 1, f }) => s <= 0.001 ? null : <group position={pos} scale={s}>
  {[-1.75, 0, 1.75].map((x, i) => <group key={x} position={[x, 0, 0]}><Box size={[1.68, 4.4, 1.5]} color={i === 1 ? "#5d7079" : "#46555f"} metal={0.35} rough={0.5} r={0.04} />
    {i === 1 ? <group position={[0, 0.7, 0.76]}><Box size={[1.45, 1.7, 0.06]} color="#1a2027" r={0.02} />{range(4).map((r) => range(8).map((k) => <Ball key={r + "" + k} r={0.05} pos={[-0.56 + k * 0.16, 0.6 - r * 0.38, 0.05]} color={(Math.floor(f / 9) * 7 + r * 5 + k * 3) % 4 < 2 ? "#ffb347" : "#4a3214"} glow={(Math.floor(f / 9) * 7 + r * 5 + k * 3) % 4 < 2 ? 1 : 0} />))}</group>
      : [1.15, -0.35].map((y) => <group key={y} position={[0, y, 0.78]} rotation={[0, 0, -f * 0.05]}><Cyl r={0.6} h={0.1} rot={[Math.PI / 2, 0, 0]} color="#c3ccd6" metal={0.8} />{[0, 1, 2].map((k) => <Box key={k} size={[0.17, 0.36, 0.04]} pos={[Math.sin(k * 2.09) * 0.33, Math.cos(k * 2.09) * 0.33, 0.06]} rot={[0, 0, -k * 2.09]} color="#161c25" r={0.02} />)}<Ball r={0.1} pos={[0, 0, 0.06]} color="#39434f" /></group>)}
  </group>)}</group>;
export const Teletype: React.FC<{ pos?: V3; rot?: V3; s?: number }> = ({ pos, rot, s = 1 }) => s <= 0.001 ? null : <group position={pos} rotation={rot} scale={s}>
  <Box size={[2.2, 1.7, 1.2]} pos={[0, -1.2, -0.1]} color="#59646f" r={0.06} /><Box size={[2.5, 0.75, 1.7]} pos={[0, 0, 0]} color="#aeb3ab" r={0.12} rough={0.55} /><Box size={[1.7, 0.95, 0.03]} pos={[0, 0.78, -0.35]} rot={[-0.25, 0, 0]} color="#efe9d8" r={0.01} rough={0.8} /><Cyl r={0.16} h={1.95} rot={[0, 0, Math.PI / 2]} pos={[0, 0.44, -0.2]} color="#20262e" />
  {range(3).map((r) => range(9).map((k) => <Cyl key={r + "" + k} r={0.075} h={0.12} pos={[-0.8 + k * 0.2, 0.42, 0.3 + r * 0.2]} color="#1a2027" metal={0.1} seg={14} />))}</group>;
export const OldPC: React.FC<{ pos?: V3; rot?: V3; s?: number; lines: TLine[]; f: number; fs?: number }> = ({ pos, rot, s = 1, lines, f, fs = 60 }) => {
  const mat = useScreen(1024, 768, (g) => { g.fillStyle = "#050a07"; g.fillRect(0, 0, 1024, 768); let y = 100; g.font = `500 ${fs}px ${MONO}`; for (const l of lines) { const n = typed(l, f); if (n < 0) continue; g.fillStyle = l.color || "#8dffb0"; g.fillText(l.t.slice(0, n), 46, y); y += fs * 1.45; } });
  return s <= 0.001 ? null : <group position={pos} rotation={rot} scale={s}><Box size={[4.2, 0.95, 3.2]} pos={[0, -2.25, 0]} color="#cfc8b4" rough={0.6} metal={0.05} r={0.06} /><Box size={[1.1, 0.16, 0.04]} pos={[1.25, -2.1, 1.61]} color="#3a3831" r={0.01} /><Box size={[1.1, 0.16, 0.04]} pos={[1.25, -2.4, 1.61]} color="#3a3831" r={0.01} /><Ball r={0.06} pos={[-1.7, -2.4, 1.62]} color={BIN} glow={1} />
    <Box size={[3.7, 3.1, 2.4]} pos={[0, -0.1, 0]} color="#d8d1bd" rough={0.6} metal={0.05} r={0.16} /><Box size={[3.2, 2.5, 0.08]} pos={[0, 0, 1.2]} color="#2a2c2a" r={0.03} /><mesh position={[0, 0, 1.25]} material={mat}><planeGeometry args={[2.95, 2.2]} /></mesh>
    <Box size={[4.0, 0.2, 1.3]} pos={[0, -2.62, 2.5]} color="#cfc8b4" r={0.05} rough={0.6} />{range(4).map((r) => range(13).map((k) => <Box key={r + "" + k} size={[0.23, 0.1, 0.22]} pos={[-1.68 + k * 0.28, -2.48, 2.08 + r * 0.27]} color="#efe9d8" r={0.03} rough={0.7} />))}</group>;
};
// hardware pieces: processor, memory stick, disk, screen
export const Cpu: React.FC<{ pos?: V3; s?: number; hot?: number; label?: string }> = ({ pos, s = 1, hot = 0, label = "CPU" }) => <group position={pos} scale={s}><Box size={[1.9, 0.18, 1.9]} color="#1f6b50" r={0.04} /><Box size={[1.45, 0.2, 1.45]} pos={[0, 0.16, 0]} color="#b9c2cc" metal={0.9} rough={0.28} r={0.05} glow={hot * 0.25} />{[0, 1, 2, 3].map((q) => <group key={q} rotation={[0, (q * Math.PI) / 2, 0]}>{range(9).map((i) => <Box key={i} size={[0.09, 0.05, 0.2]} pos={[-0.76 + i * 0.19, -0.04, 1.0]} color="#e2c675" metal={0.9} r={0.01} />)}</group>)}<Lbl t={label} pos={[0, 0.27, 0]} rot={[-Math.PI / 2, 0, 0]} h={0.5} color="#1b2028" /></group>;
export const Ram: React.FC<{ pos?: V3; s?: number }> = ({ pos, s = 1 }) => <group position={pos} scale={s}>{[-0.32, 0.32].map((z) => <group key={z} position={[0, 0.4, z]}><Box size={[2.5, 0.85, 0.09]} color="#1f6b50" r={0.03} />{range(5).map((i) => <Box key={i} size={[0.36, 0.46, 0.1]} pos={[-0.96 + i * 0.48, 0.08, 0.07]} color="#12161c" r={0.02} />)}<Box size={[2.4, 0.12, 0.1]} pos={[0, -0.38, 0]} color="#e2c675" metal={0.9} r={0.01} /></group>)}</group>;
export const Disk: React.FC<{ pos?: V3; s?: number; f?: number; hot?: number }> = ({ pos, s = 1, f = 0, hot = 0 }) => <group position={pos} scale={s}><Box size={[2.1, 0.3, 1.7]} color="#5a6877" metal={0.8} r={0.06} /><Cyl r={0.72} h={0.08} pos={[-0.25, 0.2, 0]} color="#d5dbe2" metal={1} rough={0.12} /><Cyl r={0.16} h={0.14} pos={[-0.25, 0.24, 0]} color="#5b6675" /><group position={[0.8, 0.28, 0.55]} rotation={[0, 0.72 + Math.sin(f / 7) * 0.16 * hot, 0]}><Box size={[1.05, 0.05, 0.12]} pos={[-0.5, 0, 0]} color={hot > 0.5 ? DEC : "#8b95a3"} glow={hot * 0.6} metal={0.7} r={0.02} /></group></group>;
export const Mon: React.FC<{ pos?: V3; s?: number; on?: number }> = ({ pos, s = 1, on = 1 }) => <group position={pos} scale={s}><Box size={[2.2, 1.4, 0.14]} pos={[0, 1.0, 0]} color="#222a34" metal={0.7} r={0.06} /><mesh position={[0, 1.0, 0.075]}><planeGeometry args={[2.0, 1.2]} /><meshBasicMaterial color={on > 0.5 ? "#2a6fb5" : "#10161f"} toneMapped={false} /></mesh><Box size={[0.24, 0.45, 0.14]} pos={[0, 0.15, -0.05]} color="#39434f" metal={0.7} r={0.03} /><Box size={[1.0, 0.08, 0.6]} pos={[0, -0.08, 0]} color="#39434f" metal={0.7} r={0.03} /></group>;
// big keys of a keyboard; the pressed one goes down and glows. press: 0..n = which key is down now (-1 none)
export const Keys: React.FC<any> = ({ pos, rot, s = 1, press = -1, names = ["L", "S", "Enter"] }) => { let x = 0; const w = names.map((t: string) => (t.length > 1 ? 3.0 : 1.6)), W = w.reduce((a: number, b: number) => a + b + 0.25, -0.25);
  return <group position={pos} rotation={rot} scale={s}><Box size={[W + 0.8, 0.4, 2.5]} pos={[0, -0.35, 0]} color="#39434f" metal={0.75} rough={0.34} r={0.1} />{names.map((t: string, i: number) => { const cx = -W / 2 + x + w[i] / 2; x += w[i] + 0.25; const on = Math.max(0, 1 - Math.abs(press - i) * 2.5), y = 0.25 - on * 0.28; return <group key={i} position={[cx, y, 0]}><Box size={[w[i], 0.7, 1.7]} color={on > 0.4 ? DEC : "#141a22"} glow={on * 0.7} r={0.12} rough={0.5} /><Lbl t={t} pos={[0, 0.37, 0]} rot={[-Math.PI / 2, 0, 0]} h={0.9} color={on > 0.4 ? "#10151c" : WHITE} /></group>; })}</group>; };
// shop scanner: a gun with a window, on: the red light line
export const Scanner: React.FC<any> = ({ pos, rot, s = 1, on = 0 }) => <group position={pos} rotation={rot} scale={s}><Box size={[2.6, 1.0, 1.1]} pos={[0, 1.0, 0]} color="#2f3945" metal={0.4} rough={0.4} r={0.25} /><Box size={[0.12, 0.6, 0.85]} pos={[1.3, 1.0, 0]} color="#7a1f26" glow={0.2 + on * 1.2} r={0.05} /><Box size={[0.75, 2.2, 0.8]} pos={[-0.75, -0.35, 0]} rot={[0, 0, -0.22]} color="#232c37" metal={0.3} r={0.2} /><Box size={[0.2, 0.55, 0.4]} pos={[-0.12, 0.15, 0]} color="#f2b24a" r={0.06} />
  {on > 0.05 && <mesh position={[2.45, 1.0, 0]}><planeGeometry args={[2.1, 0.07]} /><meshBasicMaterial color="#ff4a4a" transparent opacity={0.85 * on} toneMapped={false} /></mesh>}</group>;
// a packet from the shop with its bar code
const BARS = [3, 1, 2, 1, 1, 3, 1, 2, 2, 1, 3, 1, 1, 2, 1, 3, 2, 1, 1, 2];
export const Packet: React.FC<any> = ({ pos, rot, s = 1 }) => { let x = -1.0; return <group position={pos} rotation={rot} scale={s}><Box size={[3.0, 3.6, 1.0]} color="#b5622e" rough={0.6} r={0.12} /><Lbl t="Biscuits" pos={[0, 1.15, 0.53]} h={0.75} /><Box size={[2.5, 1.7, 0.04]} pos={[0, -0.6, 0.51]} color="#f1f3f5" r={0.02} rough={0.8} />{BARS.map((b, i) => { const w = b * 0.062, c = x + w / 2; x += w; return i % 2 ? null : <mesh key={i} position={[c + 0.01, -0.48, 0.545]}><planeGeometry args={[w, 1.05]} /><meshBasicMaterial color="#0c0f14" toneMapped={false} /></mesh>; })}<Lbl t="8901234" pos={[0, -1.22, 0.56]} h={0.4} color="#0c0f14" mono /></group>; };
// a car from the side (front on the left), with its rear camera; on = the camera sees
const mkShape = (pts: number[][]) => { const S = new THREE.Shape(); S.moveTo(pts[0][0], pts[0][1]); pts.slice(1).forEach((q) => (q.length === 2 ? S.lineTo(q[0], q[1]) : S.quadraticCurveTo(q[0], q[1], q[2], q[3]))); S.closePath(); return S; };
const CAR_BODY = mkShape([[-2.75, 0.32], [-2.95, 0.55, -2.85, 0.95], [-2.7, 1.2, -1.5, 1.32], [2.45, 1.38], [2.85, 1.3, 2.85, 0.9], [2.88, 0.45, 2.7, 0.32]]), CAR_TOP = mkShape([[-1.55, 1.28], [-0.7, 2.2, -0.2, 2.2], [1.1, 2.22], [1.75, 2.15, 2.35, 1.34]]);
export const Car: React.FC<any> = ({ pos, rot, s = 1, on = 0 }) => s <= 0.001 ? null : <group position={pos} rotation={rot} scale={s}>
  <mesh position={[0, 0, -1.05]}><extrudeGeometry args={[CAR_BODY, { depth: 2.1, bevelEnabled: true, bevelSize: 0.08, bevelThickness: 0.1, bevelSegments: 5, curveSegments: 18 }]} /><meshStandardMaterial color="#2f6db3" metalness={0.65} roughness={0.28} /></mesh>
  <mesh position={[0, 0, -0.92]}><extrudeGeometry args={[CAR_TOP, { depth: 1.84, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.06, bevelSegments: 4, curveSegments: 18 }]} /><meshStandardMaterial color="#141c26" metalness={0.8} roughness={0.15} /></mesh>
  <Box size={[2.0, 0.1, 1.9]} pos={[0.45, 2.24, 0]} color="#2f6db3" metal={0.65} rough={0.28} r={0.05} /><Box size={[0.13, 0.95, 0.05]} pos={[0.42, 1.76, 1.0]} color="#2f6db3" metal={0.6} r={0.02} /><Box size={[0.34, 0.06, 0.04]} pos={[0.85, 1.12, 1.17]} color="#c9d2db" metal={0.9} r={0.02} />
  {[-1.72, 1.72].map((x) => [-1.0, 1.0].map((z) => <group key={`${x}${z}`} position={[x, 0.38, z]}><Cyl r={0.52} h={0.34} rot={[Math.PI / 2, 0, 0]} color="#10151b" metal={0.1} rough={0.8} /><Cyl r={0.32} h={0.38} rot={[Math.PI / 2, 0, 0]} color="#aab4bf" metal={0.9} rough={0.25} /><Cyl r={0.09} h={0.42} rot={[Math.PI / 2, 0, 0]} color="#39434f" /></group>))}
  <Box size={[0.12, 0.2, 0.5]} pos={[-2.8, 0.95, 0.8]} color="#fff3cf" glow={0.7} r={0.05} /><Box size={[0.12, 0.24, 0.5]} pos={[2.85, 1.08, 0.8]} color="#e8464f" glow={0.6} r={0.05} /><Box size={[0.2, 0.14, 0.2]} pos={[2.93, 1.34, 0]} color="#0c1016" r={0.05} />
  {on > 0.02 && <mesh position={[2.98, 1.3, 0.2]} scale={[on, on, 1]}><shapeGeometry args={[mkShape([[0, 0], [3.2, 0.35], [3.2, -1.35]])]} /><meshBasicMaterial color={BIN} transparent opacity={0.3} toneMapped={false} side={THREE.DoubleSide} depthWrite={false} /></mesh>}
</group>;
export const MODELS: Record<string, React.FC<any>> = { car: Car, scanner: Scanner, packet: Packet, phone: Phone, rack: Rack, heli: Heli, pdp: PDP, tty: Teletype };
