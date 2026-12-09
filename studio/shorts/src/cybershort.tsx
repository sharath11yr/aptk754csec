// Cybersecurity Shorts: 9:16 (1080x1920), same layout and light theme as the ECE Shorts (EceShort in
// gptk755blend). One episode = hook -> visual story beats -> answer -> "Comment your answer!".
// The learning is in the animation: characters, packets moving between them, being caught, edited,
// copied, flooded, blocked. On-screen text stays short; the narration explains.
// Scenes are registered in CYBER_SCENES.<kind>; each gets {step, f, d} (frame inside the beat, beat length).
import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SANS, fade, rise } from "./theme";
import "@fontsource/jetbrains-mono/500.css";
import "@fontsource/jetbrains-mono/700.css";

export const MONO = `"JetBrains Mono", monospace`;
// the ECE light lab theme (gptk755blend src/lab.tsx THEMES.ece light)
export const K = {   // the light GETYR · CYBERSEC theme (gptk755blend src/lab.tsx light THEMES.cyber)
  bg: "#f4faf6", bg1: "#dff1e6", panel: "#ffffff", card: "#ffffff", soft: "#eaf5ee", line: "#bdd4c6", text: "#0b1f15", dim: "#557563",
  cyan: "#0077b6", gold: "#d96c00", green: "#00875a", red: "#d62828", violet: "#6a3fd6", wire: "#2d4a3b", grid: "rgba(0,120,80,0.06)", ink: "#ffffff",
};
const BADGE = K.green;   // channel badge colour
const W = 1000, H = 900;
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (t: number) => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const win = (p: number, a: number, b: number) => ease(interpolate(p, [a, b], [0, 1], cl));

export const T: React.FC<{ x: number; y: number; s?: number; c?: string; a?: any; w?: number; f?: string; o?: number; children: any }> =
  ({ x, y, s = 40, c = K.text, a = "middle", w = 700, f = SANS, o = 1, children }) =>
  <text x={x} y={y} fontSize={s} fill={c} textAnchor={a} fontFamily={f} fontWeight={w} opacity={o} dominantBaseline="middle">{children}</text>;

// ------------------------------------------------------------------ icons
const COLORS: Record<string, string> = { blue: K.cyan, green: K.green, red: K.red, gold: K.gold, violet: K.violet, dark: "#22303c", grey: K.dim, dim: K.dim };
const col = (c?: string) => (c && COLORS[c]) || c || K.cyan;

const Person: React.FC<{ c: string; bad?: boolean; f: number }> = ({ c, bad, f }) => {
  const bob = 3 * Math.sin(f / 9);
  return <g transform={`translate(0,${bob})`}>
    <path d="M-62,95 Q-62,22 0,22 Q62,22 62,95 Z" fill={c} />
    <circle cx={0} cy={-22} r={38} fill="#ffd9b8" stroke={c} strokeWidth={6} />
    {bad ? <><path d="M-44,-34 Q0,-92 44,-34 L44,-14 Q0,-30 -44,-14 Z" fill="#22303c" /><rect x={-36} y={-30} width={72} height={18} rx={9} fill="#22303c" />
      <circle cx={-15} cy={-21} r={5} fill="#fff" /><circle cx={15} cy={-21} r={5} fill="#fff" /></>
      : <><circle cx={-13} cy={-26} r={5} fill="#0b1f15" /><circle cx={13} cy={-26} r={5} fill="#0b1f15" /><path d="M-13,-6 Q0,4 13,-6" stroke="#0b1f15" strokeWidth={4} fill="none" strokeLinecap="round" /></>}
  </g>;
};
const Server: React.FC<{ c: string; f: number; hot?: number }> = ({ c, f, hot = 0 }) => <g>
  {[0, 1, 2].map((k) => <g key={k}><rect x={-70} y={-80 + k * 56} width={140} height={48} rx={10} fill={hot > 0.5 ? "rgba(255,77,77,0.25)" : K.soft} stroke={hot > 0.5 ? K.red : c} strokeWidth={5} />
    <circle cx={-44} cy={-56 + k * 56} r={7} fill={(Math.floor(f / 6) + k) % 3 === 0 ? K.green : K.line} /><line x1={-20} y1={-56 + k * 56} x2={50} y2={-56 + k * 56} stroke={K.line} strokeWidth={5} /></g>)}
</g>;
const Db: React.FC<{ c: string }> = ({ c }) => <g>
  <path d="M-62,-60 L-62,60 A62,20 0 0,0 62,60 L62,-60" fill={K.soft} stroke={c} strokeWidth={6} />
  <ellipse cx={0} cy={-60} rx={62} ry={20} fill={K.card} stroke={c} strokeWidth={6} />
  <path d="M-62,-10 A62,20 0 0,0 62,-10 M-62,30 A62,20 0 0,0 62,30" fill="none" stroke={c} strokeWidth={4} /></g>;
const Laptop: React.FC<{ c: string }> = ({ c }) => <g>
  <rect x={-66} y={-70} width={132} height={88} rx={10} fill={K.soft} stroke={c} strokeWidth={6} />
  <path d="M-86,30 L86,30 L72,46 L-72,46 Z" fill={c} /></g>;
const Wall: React.FC<{ c: string }> = ({ c }) => <g>
  {[0, 1, 2, 3, 4].map((r) => [0, 1].map((k) => <rect key={`${r}${k}`} x={-40 + k * 40 - (r % 2) * 20} y={-100 + r * 40} width={40} height={40} fill={r % 2 ? "#e98b5a" : "#d9703f"} stroke={K.panel} strokeWidth={3} />))}
  <rect x={-60} y={-100} width={120} height={200} fill="none" stroke={c} strokeWidth={5} /></g>;
const Cloud: React.FC<{ c: string }> = ({ c }) => <path d="M-80,40 A40,40 0 0,1 -60,-30 A55,55 0 0,1 40,-45 A45,45 0 0,1 85,40 Z" fill={K.soft} stroke={c} strokeWidth={6} />;
const Router: React.FC<{ c: string }> = ({ c }) => <g><circle r={60} fill={K.soft} stroke={c} strokeWidth={6} />
  {[0, 90, 180, 270].map((a) => <g key={a} transform={`rotate(${a})`}><line x1={12} y1={0} x2={42} y2={0} stroke={c} strokeWidth={6} /><polygon points="46,0 34,-9 34,9" fill={c} /></g>)}</g>;
const Bug: React.FC<{ c: string; f: number }> = ({ c, f }) => <g transform={`rotate(${6 * Math.sin(f / 4)})`}>
  {[-1, 1].map((s) => [-24, 0, 24].map((y) => <line key={`${s}${y}`} x1={s * 30} y1={y} x2={s * 62} y2={y + s * 0 - 14} stroke={c} strokeWidth={6} strokeLinecap="round" />))}
  <ellipse rx={38} ry={50} fill={c} /><circle cy={-56} r={22} fill={c} /><line x1={0} y1={-30} x2={0} y2={46} stroke="#fff" strokeWidth={4} /></g>;
export const KeyIcon: React.FC<{ c: string; s?: number }> = ({ c, s = 1 }) => <g transform={`scale(${s})`}>
  <circle cx={-22} cy={0} r={16} fill="none" stroke={c} strokeWidth={8} /><line x1={-6} y1={0} x2={34} y2={0} stroke={c} strokeWidth={8} strokeLinecap="round" />
  <line x1={22} y1={0} x2={22} y2={12} stroke={c} strokeWidth={7} /><line x1={32} y1={0} x2={32} y2={10} stroke={c} strokeWidth={7} /></g>;
export const Lock: React.FC<{ c: string; s?: number; open?: boolean }> = ({ c, s = 1, open }) => <g transform={`scale(${s})`}>
  <path d={open ? "M-14,-6 L-14,-24 A14,14 0 0,1 14,-24 L14,-30" : "M-14,-6 L-14,-20 A14,14 0 0,1 14,-20 L14,-6"} fill="none" stroke={c} strokeWidth={6} />
  <rect x={-20} y={-8} width={40} height={30} rx={6} fill={c} /><circle cx={0} cy={6} r={4} fill="#fff" /></g>;

const Phone: React.FC<{ c: string; f: number }> = ({ c, f }) => <g><rect x={-40} y={-75} width={80} height={150} rx={16} fill={K.soft} stroke={c} strokeWidth={6} />
  <rect x={-30} y={-58} width={60} height={100} rx={6} fill={K.card} /><circle cy={58} r={6} fill={c} /><circle cx={0} cy={-8} r={10 + 3 * Math.sin(f / 5)} fill={K.red} opacity={0.8} /></g>;
const Tower: React.FC<{ c: string; f: number }> = ({ c, f }) => <g stroke={c} strokeWidth={6} fill="none"><path d="M0,-60 L-40,90 M0,-60 L40,90 M-26,30 L26,30 M-14,-10 L14,-10" />
  {[1, 2].map((k) => <path key={k} d={`M${-22 - k * 18},${-80 - k * 6} a${30 + k * 18},${30 + k * 18} 0 0 1 ${44 + k * 36},0`} opacity={(Math.floor(f / 8) + k) % 2 ? 1 : 0.35} />)}<circle cy={-60} r={8} fill={c} /></g>;
const Sat: React.FC<{ c: string; f: number }> = ({ c, f }) => <g transform={`rotate(${-20 + 4 * Math.sin(f / 10)})`}><rect x={-26} y={-26} width={52} height={52} rx={8} fill={K.soft} stroke={c} strokeWidth={6} />
  <rect x={-100} y={-16} width={64} height={32} fill={c} opacity={0.7} /><rect x={36} y={-16} width={64} height={32} fill={c} opacity={0.7} /></g>;
const Actor: React.FC<{ a: any; f: number; hot?: number; tint?: string }> = ({ a, f, hot, tint }) => {
  const c = tint || col(a.color); const icon = a.icon || "person";
  const body = icon === "server" ? <Server c={c} f={f} hot={hot} /> : icon === "db" ? <Db c={c} /> : icon === "laptop" ? <Laptop c={c} /> :
    icon === "wall" ? <Wall c={c} /> : icon === "cloud" ? <Cloud c={c} /> : icon === "router" ? <Router c={c} /> : icon === "bug" ? <Bug c={c} f={f} /> : icon === "phone" ? <Phone c={c} f={f} /> : icon === "tower" ? <Tower c={c} f={f} /> : icon === "sat" ? <Sat c={c} f={f} /> :
    <Person c={c} bad={icon === "hacker"} f={f} />;
  return <g transform={`translate(${a.x},${a.y}) scale(${a.s || 1})`}>{body}
    {a.label && <T x={0} y={128} s={38} c={tint || K.text}>{a.label}</T>}</g>;
};

// a message travelling between actors: an envelope with short text (optional padlock)
const Packet: React.FC<{ x: number; y: number; txt?: string; c?: string; lock?: boolean; o?: number; sc?: number; shake?: number }> =
  ({ x, y, txt = "", c = K.cyan, lock, o = 1, sc = 1, shake = 0 }) => {
  const w = Math.max(120, String(txt).length * 22 + (lock ? 70 : 40));
  return <g transform={`translate(${x + shake},${y}) scale(${sc})`} opacity={o}>
    <rect x={-w / 2} y={-34} width={w} height={68} rx={14} fill={K.card} stroke={c} strokeWidth={5} />
    <polyline points={`${-w / 2 + 6},-28 0,6 ${w / 2 - 6},-28`} fill="none" stroke={c} strokeWidth={3} opacity={0.35} />
    {lock && <g transform={`translate(${-w / 2 + 34},4)`}><Lock c={K.gold} s={0.9} /></g>}
    <T x={lock ? 18 : 0} y={2} s={32} c={c} f={MONO}>{txt}</T></g>;
};

// ------------------------------------------------------------------ 1. story: actors + moving messages
/* visual = {kind:"story", actors:{A:{label,icon,x,y,color}}, acts:[[step0 actions], [step1 actions], ...]}
   actions: send {from,to,msg,via,edit,copy,lock,c,back}, flood {from,to,n,msg}, block {from,at,msg},
   mark {who,text,c}, key {who,c,label}, say {who,text}, link {from,to,c,dash,label}, spread {from,to:[..]},
   swap {who,icon,label,c} (actor changes, e.g. masquerade), hot {who} */
const pos = (A: any, id: string) => A[id] ? [A[id].x, A[id].y] : [W / 2, H / 2];
const Story: React.FC<any> = ({ actors = {}, acts = [], step, f, d }) => {
  const p = interpolate(f, [d * 0.04, d * 0.9], [0, 1], cl);
  const A: any = JSON.parse(JSON.stringify(actors));
  const past = acts.slice(0, step).flat(); const now = acts[step] || [];
  const tint: Record<string, string> = {}; const hot: Record<string, number> = {};
  const apply = (x: any, done: boolean) => {
    if (x.a === "swap" && (done || p > 0.4)) Object.assign(A[x.who], { ...x, a: undefined });
    if (x.a === "spread") (x.to || []).forEach((t: string, k: number) => { if (done || p > 0.25 + 0.6 * (k + 1) / (x.to.length + 1)) tint[t] = K.red; });
    if (x.a === "flood" && !done) hot[x.to] = p;
    if (x.a === "flood" && done && x.down) hot[x.to] = 1;
    if (x.a === "hot") hot[x.who] = 1;
    if (x.a === "infect") tint[x.who] = K.red;
  };
  past.forEach((x: any) => apply(x, true)); now.forEach((x: any) => apply(x, false));
  const out: any[] = []; const top: any[] = [];
  const persistent = (x: any, k: string, o: number) => {
    if (x.a === "mark") { const [ax, ay] = pos(A, x.who); out.push(<g key={k} opacity={o}><rect x={ax - 110} y={ay - 190} width={220} height={56} rx={28} fill={col(x.c) || K.green} /><T x={ax} y={ay - 161} s={30} c={K.ink}>{x.text}</T></g>); }
    if (x.a === "key") { const [ax, ay] = pos(A, x.who); const dx = x.dx ?? 90; out.push(<g key={k} opacity={o} transform={`translate(${ax + dx},${ay + (x.dy ?? 40)})`}><KeyIcon c={col(x.c)} s={1.3} />{x.label && <T x={6} y={44} s={26} c={col(x.c)}>{x.label}</T>}</g>); }
    if (x.a === "link") { const [x1, y1] = pos(A, x.from), [x2, y2] = pos(A, x.to); out.unshift(<g key={k} opacity={o}><line x1={x1} y1={y1} x2={x2} y2={y2} stroke={col(x.c) || K.line} strokeWidth={x.w || 8} strokeDasharray={x.dash ? "18 14" : undefined} strokeLinecap="round" opacity={0.5} />
      {x.label && <T x={(x1 + x2) / 2} y={(y1 + y2) / 2 - 34} s={28} c={col(x.c) || K.dim}>{x.label}</T>}</g>); }
    if (x.a === "tunnel") { const [x1, y1] = pos(A, x.from), [x2, y2] = pos(A, x.to); out.unshift(<g key={k} opacity={o}><rect x={x1} y={y1 - 50} width={x2 - x1} height={100} rx={50} fill="rgba(0,135,90,0.10)" stroke={K.green} strokeWidth={5} strokeDasharray="14 10" />
      <T x={(x1 + x2) / 2} y={y1 - 78} s={28} c={K.green}>{x.label || "encrypted tunnel"}</T></g>); }
  };
  past.forEach((x: any, i: number) => persistent(x, `p${i}`, 1));
  now.forEach((x: any, i: number) => { persistent(x, `n${i}`, fade(f, 0, 10));
    const k = `a${i}`; const c = col(x.c);
    if (x.a === "send") {
      const [x1, y1] = pos(A, x.back ? x.to : x.from), [x2, y2] = pos(A, x.back ? x.from : x.to);
      const lift = -150;
      if (x.via) {
        const [vx, vy] = pos(A, x.via);
        const t1 = win(p, 0, 0.32), t2 = win(p, 0.62, 0.95); const held = p >= 0.32 && p < 0.62;
        const px = p < 0.62 ? lerp(x1, vx, t1) : lerp(vx, x2, t2), py = (p < 0.62 ? lerp(y1, vy, t1) : lerp(vy, y2, t2)) + (held ? -175 : lift * Math.sin(Math.PI * (p < 0.62 ? t1 : t2)) * 0.4);
        const edited = x.edit && p > 0.48; const caught = held || (p >= 0.32 && p < 0.66);
        top.push(<g key={k}>
          {held && <circle cx={vx} cy={vy - 175} r={95 + 8 * Math.sin(f / 3)} fill="none" stroke={K.red} strokeWidth={5} strokeDasharray="12 10" />}
          <Packet x={px} y={py} txt={edited ? x.edit : x.msg} c={edited ? K.red : c} lock={x.lock} shake={held && x.edit ? 4 * Math.sin(f * 2) : 0} />
          {x.copy && p > 0.4 && <Packet x={vx + 120} y={vy - 120} txt={x.msg} c={K.violet} sc={0.75} o={fade(f, d * 0.4, 8)} />}
          {caught && x.edit && p > 0.4 && p < 0.62 && <g transform={`translate(${vx + 110},${vy - 230}) rotate(-30)`}><rect x={-8} y={-50} width={16} height={70} rx={4} fill={K.gold} /><polygon points="-8,20 8,20 0,40" fill="#0b1f15" /></g>}
        </g>);
      } else {
        const t = win(p, x.t0 ?? 0, x.t1 ?? 0.92);
        const px = lerp(x1, x2, t), py = lerp(y1, y2, t) + lift * Math.sin(Math.PI * t) * (x.arc ?? 0.35);
        top.push(<Packet key={k} x={px} y={py} txt={x.msg} c={c} lock={x.lock} o={t >= 1 ? 0.9 : 1} />);
        if (x.copy) { const [sx, sy] = pos(A, x.copy); const tc = win(p, 0.45, 0.9); const mx = lerp(x1, x2, 0.45), my = lerp(y1, y2, 0.45) + lift * Math.sin(Math.PI * 0.45) * 0.35;
          if (p > 0.45) top.push(<Packet key={k + "c"} x={lerp(mx, sx, tc)} y={lerp(my, sy - 60, tc)} txt={x.msg} c={K.violet} sc={0.8} o={0.85} />); }
      }
    }
    if (x.a === "block") {
      const [x1, y1] = pos(A, x.from), [bx, by] = pos(A, x.at);
      const t = p < 0.5 ? win(p, 0, 0.5) : 1 - 0.35 * win(p, 0.5, 0.8); const px = lerp(x1, bx - 90, t);
      top.push(<g key={k}><Packet x={px} y={lerp(y1, by, t)} txt={x.msg} c={p > 0.5 ? K.red : c} />
        {p > 0.5 && <g transform={`translate(${bx - 90},${by - 90})`} opacity={fade(f, d * 0.5, 6)}><circle r={36} fill={K.red} /><path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="#fff" strokeWidth={8} strokeLinecap="round" /></g>}</g>);
    }
    if (x.a === "flood") {
      const froms = Array.isArray(x.from) ? x.from : [x.from]; const [x2, y2] = pos(A, x.to); const n = x.n || 24;
      for (let j = 0; j < n; j++) { const [x1, y1] = pos(A, froms[j % froms.length]); const ph = ((f * 1.6 + j * (60 / n) * 3) % 60) / 60;
        if (f < j * 1.5) continue;
        top.push(<Packet key={k + j} x={lerp(x1, x2, ph)} y={lerp(y1, y2, ph) + ((j * 37) % 120 - 60) * Math.sin(Math.PI * ph)} txt={x.msg || "SYN"} c={K.red} sc={0.55} />); }
      top.push(<g key={k + "m"} transform={`translate(${x2 - 90},${y2 + 170})`}><rect width={180} height={26} rx={13} fill={K.line} /><rect width={180 * Math.min(1, 0.2 + p)} height={26} rx={13} fill={p > 0.6 ? K.red : K.gold} /><T x={90} y={58} s={26} c={p > 0.6 ? K.red : K.dim}>{p > 0.6 ? "overloaded" : "load"}</T></g>);
    }
    if (x.a === "spread") { const [x1, y1] = pos(A, x.from);
      (x.to || []).forEach((t: string, j: number) => { const [x2, y2] = pos(A, t); const a0 = 0.6 * j / (x.to.length + 1), tt = win(p, a0, a0 + 0.35);
        if (tt > 0 && tt < 1) top.push(<g key={k + j} transform={`translate(${lerp(x1, x2, tt)},${lerp(y1, y2, tt) - 100 * Math.sin(Math.PI * tt)}) scale(0.45)`}><Bug c={K.red} f={f} /></g>); }); }
    if (x.a === "say") { const [ax, ay] = pos(A, x.who); const w = Math.max(160, String(x.text).length * 21 + 50); const bx = Math.min(W - w / 2 - 10, Math.max(w / 2 + 10, ax + (x.dx ?? 0)));
      top.push(<g key={k} opacity={fade(f, 0, 8)}><rect x={bx - w / 2} y={ay - 250} width={w} height={70} rx={22} fill={K.card} stroke={K.wire} strokeWidth={4} /><polygon points={`${ax - 14},${ay - 181} ${ax + 14},${ay - 181} ${ax},${ay - 150}`} fill={K.wire} />
        <T x={bx} y={ay - 214} s={32} c={K.text}>{x.text}</T></g>); }
  });
  return <g>{out}{Object.entries(A).map(([id, a]: any) => <Actor key={id} a={a} f={f} hot={hot[id]} tint={tint[id]} />)}{top}</g>;
};

// ------------------------------------------------------------------ 2. stack (buffer overflow)
/* {kind:"stack", size:8, input:"AAAAAAAAAAAAXXXX", slots:["return address","saved frame"]}
   step 0: empty stack, 1: input copied, 2: overflow highlighted */
const Stack: React.FC<any> = ({ size = 8, input = "", slots = ["return addr", "saved frame"], step, f, d }) => {
  const cw = 92, x0 = W / 2 - (4 * cw) / 2, rowsBuf = Math.ceil(size / 4); const rows = rowsBuf + slots.length;
  const rh = 92, y0 = 90 + (8 - rows) * 8; const p = interpolate(f, [d * 0.05, d * 0.85], [0, 1], cl);
  const shown = step === 0 ? 0 : step === 1 ? Math.floor(input.length * p) : input.length;
  const cells: any[] = [];
  // buffer from bottom row upward, slots above it (higher addresses)
  for (let i = 0; i < size + slots.length * 4; i++) {
    const r = rows - 1 - Math.floor(i / 4), c = i % 4; const inBuf = i < size; const ch = i < shown ? input[i] : "";
    const over = !inBuf && ch; cells.push(<g key={i}><rect x={x0 + c * cw} y={y0 + r * rh} width={cw - 6} height={rh - 6} rx={8} fill={over ? "rgba(255,77,77,0.18)" : ch ? "rgba(56,214,255,0.15)" : K.card} stroke={over ? K.red : inBuf ? K.cyan : K.gold} strokeWidth={4} />
      <T x={x0 + c * cw + cw / 2 - 3} y={y0 + r * rh + rh / 2} s={44} f={MONO} c={over ? K.red : K.cyan}>{ch}</T></g>);
  }
  return <g>{cells}
    {slots.map((s: string, j: number) => <T key={j} x={x0 - 20} y={y0 + j * rh + rh / 2} a="end" s={30} c={K.gold}>{s}</T>)}
    <T x={x0 - 20} y={y0 + (slots.length + rowsBuf / 2) * rh} a="end" s={30} c={K.cyan}>{`buf[${size}]`}</T>
    <T x={x0 + 4 * cw + 20} y={y0 + 10} a="start" s={26} c={K.dim}>high</T><T x={x0 + 4 * cw + 20} y={y0 + rows * rh - 20} a="start" s={26} c={K.dim}>low</T>
    <line x1={x0 + 4 * cw + 50} y1={y0 + rows * rh - 50} x2={x0 + 4 * cw + 50} y2={y0 + 40} stroke={K.dim} strokeWidth={4} /><polygon points={`${x0 + 4 * cw + 50},${y0 + 30} ${x0 + 4 * cw + 40},${y0 + 50} ${x0 + 4 * cw + 60},${y0 + 50}`} fill={K.dim} />
    {step >= 2 && <T x={W / 2} y={y0 + rows * rh + 60} s={40} c={K.red}>{"return address overwritten!"}</T>}
  </g>;
};

// ------------------------------------------------------------------ 3. input box -> query -> database (SQL injection / XSS)
/* {kind:"inject", field:"username", typed:"' OR '1'='1", pre:"SELECT * FROM users WHERE name='", post:"'", rows:[..], mode:"sql"|"xss"} */
const Inject: React.FC<any> = ({ field = "username", typed = "", pre = "", post = "", rows = [], mode = "sql", step, f, d }) => {
  const p = interpolate(f, [d * 0.05, d * 0.7], [0, 1], cl); const n = step === 0 ? Math.floor(typed.length * p) : typed.length;
  const caret = Math.floor(f / 12) % 2 === 0 && step === 0 ? "|" : "";
  return <g>
    <T x={80} y={70} a="start" s={32} c={K.dim}>{field}</T>
    <rect x={70} y={100} width={860} height={100} rx={18} fill={K.card} stroke={K.cyan} strokeWidth={5} />
    <T x={100} y={152} a="start" s={44} f={MONO} c={K.text}>{typed.slice(0, n) + caret}</T>
    {step >= 1 && <g opacity={fade(f, 0, 10)}>
      <T x={80} y={270} a="start" s={30} c={K.dim}>{mode === "sql" ? "the server builds the query:" : "the page shows the comment:"}</T>
      <rect x={70} y={300} width={860} height={170} rx={18} fill="#0b1f15" />
      <text x={95} y={355} fontFamily={MONO} fontSize={30} fill="#9fe8c4">{pre}<tspan fill="#ff8a8a" fontWeight={700}>{typed}</tspan>{post}</text>
      {mode === "sql" && <T x={500} y={430} s={28} c="#ffd58a" f={MONO}>{"'1'='1' is always TRUE"}</T>}</g>}
    {step >= 2 && (mode === "sql" ? <g transform="translate(500,620)"><Db c={K.red} />
      {rows.map((r: string, i: number) => { const t = interpolate(f, [i * 6, i * 6 + 18], [0, 1], cl); return <g key={i} opacity={t}><rect x={-400 + (i % 2) * 420} y={90 + Math.floor(i / 2) * 60 - 0 * t} width={380} height={50} rx={12} fill="rgba(255,77,77,0.18)" stroke={K.red} strokeWidth={3} /><T x={-210 + (i % 2) * 420} y={115 + Math.floor(i / 2) * 60} s={26} f={MONO} c={K.red}>{r}</T></g>; })}</g>
      : <g transform="translate(500,640)" opacity={fade(f, 0, 8)}><rect x={-300} y={-110} width={600} height={220} rx={20} fill={K.card} stroke={K.red} strokeWidth={5} />
        <T x={0} y={-60} s={34} c={K.red}>{"script runs in the victim's browser"}</T><Packet x={0} y={30 + 10 * Math.sin(f / 5)} txt="cookie" c={K.red} /></g>)}
  </g>;
};

// ------------------------------------------------------------------ 4. hash machine (hashing, salting, integrity)
/* {kind:"hash", inputs:[{txt,out,salt}], algo:"SHA-256"}: step k shows input k going through */
const Hash: React.FC<any> = ({ inputs = [], algo = "SHA-256", step, f, d }) => {
  const p = interpolate(f, [d * 0.05, d * 0.8], [0, 1], cl);
  return <g>
    <rect x={380} y={110} width={240} height={160} rx={26} fill={K.violet} /><T x={500} y={175} s={40} c="#fff">{algo}</T>
    <g transform={`translate(500,240) rotate(${f * 6})`}>{[0, 60, 120].map((a) => <line key={a} x1={-30} y1={0} x2={30} y2={0} transform={`rotate(${a})`} stroke="#fff" strokeWidth={6} />)}</g>
    {inputs.map((it: any, i: number) => { if (i > step) return null; const t = i < step ? 1 : p;
      const y = 400 + i * 190; const inX = lerp(130, 420, win(t, 0, 0.4));
      return <g key={i}>
        <g opacity={t < 0.4 ? 1 : 0.35}><Packet x={i < step ? 180 : inX} y={i < step ? y : lerp(y, 190, win(t, 0, 0.4))} txt={it.txt} c={K.cyan} sc={0.9} />{it.salt && <Packet x={180} y={y + 70} txt={"+ " + it.salt} c={K.gold} sc={0.7} />}</g>
        {t > 0.5 && <g opacity={fade(f, i < step ? -99 : d * 0.5, 10)}><rect x={430} y={y - 40} width={500} height={80} rx={16} fill="rgba(180,140,255,0.15)" stroke={K.violet} strokeWidth={4} /><T x={680} y={y} s={32} f={MONO} c={K.violet}>{it.out}</T></g>}
      </g>; })}
  </g>;
};

// ------------------------------------------------------------------ 5. worked maths (RSA, Diffie-Hellman, mod arithmetic)
/* {kind:"math", lines:[{t:"n = p × q = 33", at:1, c:"green"}], title:"RSA"} */
const MathS: React.FC<any> = ({ lines = [], title, step, f }) => {
  const vis = lines.filter((l: any) => (l.at ?? 0) <= step); const gap = Math.min(120, 760 / Math.max(5, lines.length));
  return <g>{title && <T x={W / 2} y={50} s={42} c={K.gold}>{title}</T>}
    {vis.map((l: any, i: number) => { const cur = (l.at ?? 0) === step; return <g key={i} opacity={fade(f, cur ? 4 + i * 4 : -99, 8)} transform={`translate(0,${cur ? rise(f, 4 + i * 4, 20) : 0})`}>
      {cur && <rect x={60} y={130 + i * gap - gap / 2 + 8} width={880} height={gap - 16} rx={16} fill="rgba(255,181,71,0.12)" />}
      <T x={W / 2} y={130 + i * gap} s={l.s || 50} f={MONO} c={l.c ? col(l.c) : K.text}>{l.t}</T></g>; })}
    {!vis.length && <T x={W / 2} y={480} s={260} c={K.green} o={0.6 + 0.3 * Math.sin(f / 6)} f={MONO}>?</T>}</g>;
};

// ------------------------------------------------------------------ 6. layered stack (OSI / TCP-IP), table, CIA triad
const Layers: React.FC<any> = ({ layers = [], hl = [], hl_at = 1, note, step, f }) => {
  const h = 760 / layers.length;
  return <g>{layers.map((l: string, i: number) => { const on = step >= hl_at && hl.includes(i); const pulse = on ? 1 + 0.02 * Math.sin(f / 4) : 1;
    return <g key={i} transform={`translate(500,${60 + i * h + h / 2}) scale(${pulse})`}><rect x={-330} y={-h / 2 + 6} width={660} height={h - 12} rx={16} fill={on ? K.red : K.soft} stroke={on ? K.red : K.cyan} strokeWidth={4} />
      <T x={0} y={0} s={Math.min(44, h * 0.45)} c={on ? K.ink : K.text}>{l}</T></g>; })}
    {note && step >= hl_at && <T x={W / 2} y={860} s={36} c={K.red}>{note}</T>}</g>;
};
const Table: React.FC<any> = ({ rows = [], hl = -1, hl_at = 1, head, step, f }) => {
  const rh = Math.min(110, 780 / (rows.length + (head ? 1 : 0)));
  const all = head ? [head, ...rows] : rows;
  return <g>{all.map((r: string[], i: number) => { const isH = head && i === 0; const on = !isH && step >= hl_at && (head ? i - 1 : i) === hl; const vis = isH || step >= ((r as any).at ?? 0);
    return vis ? <g key={i} opacity={fade(f, 0, 8)}><rect x={60} y={50 + i * rh} width={880} height={rh - 10} rx={12} fill={isH ? K.green : on ? "rgba(0,135,90,0.14)" : K.card} stroke={on ? K.green : K.line} strokeWidth={on ? 5 : 3} />
      {r.map((c: string, j: number) => <T key={j} x={60 + (880 / r.length) * (j + 0.5)} y={50 + i * rh + (rh - 10) / 2} s={Math.min(40, rh * 0.42)} f={j === 0 ? SANS : MONO} c={isH ? K.ink : on ? K.green : K.text}>{c}</T>)}</g> : null; })}</g>;
};
const Triad: React.FC<any> = ({ hl = -1, hl_at = 1, labels = ["Confidentiality", "Integrity", "Availability"], note, step, f }) => {
  const P = [[500, 120], [190, 680], [810, 680]]; const tc = [K.cyan, K.green, K.gold];
  return <g><polygon points={P.map((p) => p.join(",")).join(" ")} fill="rgba(0,135,90,0.05)" stroke={K.wire} strokeWidth={6} />
    {P.map(([x, y], i) => { const on = step >= hl_at && hl === i; return <g key={i} transform={`translate(${x},${y}) scale(${on ? 1.12 + 0.03 * Math.sin(f / 4) : 1})`}>
      <circle r={86} fill={on ? tc[i] : K.card} stroke={tc[i]} strokeWidth={7} /><T x={0} y={4} s={64} c={on ? K.ink : tc[i]}>{labels[i][0]}</T>
      <T x={0} y={130} s={38} c={tc[i]}>{labels[i]}</T></g>; })}
    <g transform="translate(500,470)"><Lock c={K.text} s={2.2} /></g>
    {note && step >= hl_at && <T x={W / 2} y={870} s={36} c={K.red}>{note}</T>}</g>;
};

// ------------------------------------------------------------------ 7. terminal (Linux / Kali tools)
/* {kind:"term", cmd:"nmap -sV 10.0.0.5", out:["22/tcp open ssh"...], hl:[2], prompt:"kali@kali:~$"}
   step 0: command typed, 1: output appears, 2+: highlighted lines */
const Term: React.FC<any> = ({ cmd = "", out = [], hl = [], prompt = "kali@kali:~$", step, f, d }) => {
  const p = interpolate(f, [d * 0.05, d * 0.6], [0, 1], cl); const n = step === 0 ? Math.floor(cmd.length * p) : cmd.length;
  const lines = step >= 1 ? out : []; const shownL = step === 1 ? Math.ceil(lines.length * interpolate(f, [d * 0.05, d * 0.7], [0, 1], cl)) : lines.length;
  const lh = Math.min(62, 620 / Math.max(6, out.length + 1)); const fs = Math.min(34, lh * 0.62);
  return <g>
    <rect x={30} y={40} width={940} height={820} rx={22} fill="#0b1f15" />
    <rect x={30} y={40} width={940} height={60} rx={22} fill="#123526" /><rect x={30} y={80} width={940} height={20} fill="#123526" />
    {[0, 1, 2].map((k) => <circle key={k} cx={70 + k * 34} cy={70} r={11} fill={["#ff5f57", "#febc2e", "#28c840"][k]} />)}
    <T x={500} y={72} s={26} c="#9fe8c4" f={MONO}>terminal</T>
    <text x={60} y={160} fontFamily={MONO} fontSize={fs} fill="#19ff8c" fontWeight={700}>{prompt} <tspan fill="#e8fff2">{cmd.slice(0, n)}{step === 0 && Math.floor(f / 12) % 2 === 0 ? "█" : ""}</tspan></text>
    {lines.slice(0, shownL).map((l: string, i: number) => { const on = step >= 2 && hl.includes(i);
      return <g key={i}>{on && <rect x={46} y={160 + (i + 1) * lh - lh * 0.72} width={908} height={lh * 0.95} rx={8} fill="rgba(255,181,71,0.22)" />}
        <text x={60} y={160 + (i + 1) * lh} fontFamily={MONO} fontSize={fs} fill={on ? "#ffd58a" : "#cfe9db"}>{l}</text></g>; })}
  </g>;
};

export const CYBER_SCENES: Record<string, React.FC<any>> = { story: Story, stack: Stack, inject: Inject, hash: Hash, math: MathS, layers: Layers, table: Table, triad: Triad, term: Term };

// ------------------------------------------------------------------ layout (same as EceShort)
export const FPS = 30;
export const beatFrames = (b: any) => b.frames || Math.round((String(b.say || "").split(" ").length / 2.5 + 1) * FPS);
export const shortTotal = (ep: any) => (ep.beats || []).reduce((a: number, b: any) => a + beatFrames(b), 0) || 60;

const Visual: React.FC<{ v: any; step: number; f: number; d: number }> = ({ v, step, f, d }) => {
  const Comp = CYBER_SCENES[v?.kind]; if (!Comp) return null;
  return <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" style={{ overflow: "visible" }}><Comp {...v} step={step} f={f} d={d} /></svg>;
};

const Beat: React.FC<{ ep: any; b: any; i: number; d: number }> = ({ ep, b, i, d }) => {
  const f = useCurrentFrame();
  const role = b.role || "explain"; const isHook = role === "hook", isAns = role === "answer", isCta = role === "cta";
  const panelY = isHook ? 820 : 300, panelH = isHook ? 700 : 900;
  const big = b.show || "";
  const thinkLeft = b.think ? Math.max(0, Math.ceil((d - f) / FPS)) : 0;
  return <AbsoluteFill>
    {(!isCta || ep.visual) && <div style={{ position: "absolute", left: 40, top: panelY, width: 1000, height: panelH, borderRadius: 40, background: K.panel, border: `3px solid ${K.line}`, boxShadow: "0 10px 40px rgba(11,31,21,0.10)", padding: isHook ? 30 : 20, boxSizing: "border-box", opacity: isCta ? 0.12 : 1 }}>
      <div style={{ width: "100%", height: "100%" }}><Visual v={{ ...ep.visual, ...(b.visual || {}) }} step={b.step ?? i} f={f} d={d} /></div></div>}
    {isHook && <div style={{ position: "absolute", left: 60, right: 60, top: 230, height: 560, display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: big.length > 70 ? 70 : 84, lineHeight: 1.15, color: K.text, opacity: fade(f, 0, 8), transform: `scale(${interpolate(f, [0, 14], [1.12, 1], { extrapolateRight: "clamp" })})` }}>{big}</div></div>}
    {!isHook && !isCta && !b.think && big && <div style={{ position: "absolute", left: 60, right: 60, top: 1235, minHeight: 260, display: "flex", alignItems: "flex-start", justifyContent: "center", textAlign: "center" }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: isAns ? (big.length > 40 ? 54 : big.length > 24 ? 66 : 84) : (big.length > 60 ? 54 : 64), lineHeight: 1.2, color: isAns ? K.green : K.text, opacity: fade(f, 2, 8), transform: `translateY(${rise(f, 2, 30)}px)`,
        ...(isAns ? { background: "rgba(0,135,90,0.10)", border: `5px solid ${K.green}`, borderRadius: 30, padding: "20px 40px" } : {}) }}>{isAns && <div style={{ fontSize: 36, letterSpacing: 6, color: K.green, marginBottom: 8 }}>ANSWER</div>}{big}</div></div>}
    {b.think && <div style={{ position: "absolute", top: 1235, width: "100%", textAlign: "center", fontFamily: SANS, fontWeight: 800 }}>
      <div style={{ fontSize: 60, color: K.text }}>{big}</div><div style={{ fontSize: 46, color: K.gold, marginTop: 14 }}>Pause and think!</div><div style={{ fontSize: 130, color: K.gold, marginTop: 0 }}>{thinkLeft || ""}</div></div>}
    {isCta && <div style={{ position: "absolute", left: 60, right: 60, top: 520, textAlign: "center", fontFamily: SANS }}>
      <div style={{ fontSize: 96, fontWeight: 800, color: K.gold, transform: `scale(${1 + 0.04 * Math.sin(f / 5)})` }}>Comment your answer!</div>
      <div style={{ fontSize: 50, fontWeight: 600, color: K.text, marginTop: 40, lineHeight: 1.3 }}>{big}</div>
      <svg width="200" height="200" viewBox="0 0 100 100" style={{ marginTop: 60, transform: `translateY(${10 * Math.sin(f / 4)}px)` }}><path d="M50 10 V80 M20 55 L50 85 L80 55" stroke={K.gold} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg></div>}
  </AbsoluteFill>;
};

export const CyberShort: React.FC<{ ep: any }> = ({ ep }) => {
  const f = useCurrentFrame(); const { durationInFrames } = useVideoConfig();
  let at = 0;
  return <AbsoluteFill style={{ background: `repeating-linear-gradient(0deg, rgba(0,120,80,0.025) 0 2px, transparent 2px 6px), linear-gradient(${K.grid} 2px, transparent 2px) 0 0 / 60px 60px, linear-gradient(90deg, ${K.grid} 2px, transparent 2px) 0 0 / 60px 60px, linear-gradient(180deg, ${K.bg} 0%, ${K.bg1} 100%)`, color: K.text }}>
    {/* header: channel badge only (no category or year labels) */}
    <div style={{ position: "absolute", top: 60, left: 50, right: 60, display: "flex", justifyContent: "flex-start", fontFamily: SANS, fontWeight: 800 }}>
      <div style={{ fontSize: 34, color: K.ink, background: BADGE, padding: "8px 24px", borderRadius: 16, letterSpacing: 3 }}>{ep.tag || "GETYR · CYBERSEC"}</div>
    </div>
    {(ep.beats || []).map((b: any, i: number) => { const d = beatFrames(b); const from = at; at += d;
      return <Sequence key={i} from={from} durationInFrames={d}><Beat ep={ep} b={b} i={i} d={d} />{b.audio && <Audio src={staticFile(`audio/${b.audio}`)} />}</Sequence>; })}
    <div style={{ position: "absolute", left: 60, right: 60, top: 1560, height: 10, borderRadius: 5, background: K.line }}><div style={{ width: `${100 * f / durationInFrames}%`, height: "100%", borderRadius: 5, background: BADGE }} /></div>
    <div style={{ position: "absolute", top: 1590, width: "100%", textAlign: "center", fontFamily: MONO, fontWeight: 700, fontSize: 34, color: K.dim, letterSpacing: 6 }}>{"> GETYR CYBERSEC_"}</div>
  </AbsoluteFill>;
};
