"""A picture was corrected after the render: keep the voice and draw only the parts that show it.   python redraw.py <ep> <v/ep/props.json>
Puts the new pictures of episodes/<ep>.json into the props of the old run (its timing stays) and writes the touched frame ranges to <props folder>/redraw.json."""
import json, pathlib, sys


def merge(old: dict, new: dict):
    """(props with the new pictures and the old timing, [first, last frame] of every changed beat)"""
    keep = ("cues", "frames", "audio"); a, b = old["beats"], new["beats"]
    assert [x["say"] for x in a] == [x["say"] for x in b], "the spoken text changed: this needs a new voice, not only new pictures"
    ranges, f = [], 0
    for x, y in zip(a, b):
        same = {k: v for k, v in x.items() if k not in keep} == y and x["scene"] == y["scene"] and old["sets"][x["scene"]] == new["sets"][y["scene"]] and old["chapters"].get(x["scene"]) == new["chapters"].get(y["scene"])
        if not same: ranges.append([f, f + x["frames"] - 1])
        f += x["frames"]
    return {**new, "beats": [{**y, **{k: x[k] for k in keep}} for x, y in zip(a, b)]}, ranges


if __name__ == "__main__":
    p = pathlib.Path(sys.argv[2]); d = json.loads(p.read_text())
    d["ep"], r = merge(d["ep"], json.loads(pathlib.Path(f"episodes/{sys.argv[1]}.json").read_text()))
    p.write_text(json.dumps(d, ensure_ascii=False)); (p.parent / "redraw.json").write_text(json.dumps(r)); print(sys.argv[1], "changed frames:", r)
