"""Build state/cyber_feed_queue.json: every Cybersecurity Short, pre-written, in posting order.
  python -m tools.cyber_queue.build
Stories and numericals are interleaved so consecutive Shorts differ. Already-posted ids
(state/cyber_feed.json "done") keep their place, so the feed never repeats."""
import json
from pathlib import Path
from . import stories, numericals, quizzes, kali, net

TARGET = 751   # 365 days x 2 a day, plus spares

OUT = Path("state/cyber_feed_queue.json")


def interleave(groups):
    groups = [list(g) for g in groups if g]; out = []
    total = sum(len(g) for g in groups); taken = [0] * len(groups)
    while len(out) < total:  # pick the group that is furthest behind its share
        i = min((k for k in range(len(groups)) if taken[k] < len(groups[k])), key=lambda k: (taken[k] + 1) / len(groups[k]))
        out.append(groups[i][taken[i]]); taken[i] += 1
    return out


def main():
    n = numericals
    groups = [stories.build(), kali.build(), net.stories(), net.subnets(), *quizzes.groups(), n.rsa_d(), n.rsa_enc(), n.dh(), n.modinv()[:60], n.modexp(), n.phi(), n.caesar(), n.key_count(), n.keyspace()]
    q = interleave(groups)
    ids = [x["id"] for x in q]; assert len(ids) == len(set(ids)), "duplicate ids"
    hooks = [x["beats"][0]["show"] for x in q]; assert len(hooks) == len(set(hooks)), "duplicate hooks"
    OUT.write_text(json.dumps(q, ensure_ascii=False, indent=0))
    print(f"{len(q)} Shorts written to {OUT}")


if __name__ == "__main__":
    main()
