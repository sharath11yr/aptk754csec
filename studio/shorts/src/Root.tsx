import React from "react";
import { Composition } from "remotion";
import { CyberShort, shortTotal } from "./cybershort";

const SAMPLE = { id: "sample", visual: { kind: "story", actors: { A: { label: "Alice", x: 150, y: 520, color: "blue" }, B: { label: "Bob", x: 850, y: 520, color: "green" } }, acts: [[{ a: "send", from: "A", to: "B", msg: "hi" }]] },
  beats: [{ role: "hook", show: "What happens?", say: "What happens?", step: 0 }] };

export const Root: React.FC = () => (
  <Composition id="CyberShort" component={CyberShort as any} fps={30} width={1080} height={1920} durationInFrames={60}
    defaultProps={{ ep: SAMPLE }} calculateMetadata={({ props }: any) => ({ durationInFrames: shortTotal(props.ep) })} />
);
