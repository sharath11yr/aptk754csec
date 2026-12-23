import React from "react";
import { Composition } from "remotion";
import { Course3D, CourseThumb, courseTotal } from "./Course3D";
const empty = { ep: { id: "none", beats: [{ scene: "a", frames: 30, say: "" }], sets: { a: { type: "end" } }, chapters: {} } };
export const Root: React.FC = () => <><Composition id="Course3D" component={Course3D as any} fps={30} width={1920} height={1080} durationInFrames={30} defaultProps={empty as any}
  calculateMetadata={({ props }: any) => ({ durationInFrames: courseTotal(props.ep), width: props.ep.portrait ? 1080 : 1920, height: props.ep.portrait ? 1920 : 1080 })} />
  <Composition id="CourseThumb" component={CourseThumb as any} fps={30} width={1920} height={1080} durationInFrames={30} defaultProps={{ ...empty, t: { lines: ["", ""], n: 1 } } as any} calculateMetadata={({ props }: any) => ({ durationInFrames: courseTotal(props.ep) })} /></>;
