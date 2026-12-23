"""Reels for Linux 20, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "sort command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx20_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 20, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Why does Linux put 100 before 9?", "sort compares letter by letter, sort -n compares numbers.", "10, 100, 9. Linux thinks this is sorted")
L.scene("a", "Is that a mistake?", dict(type="stage", acc="amber", items=[B("sort", -2.2, 3.9, "0", (3.8, 1.1, 0.8), "red", mono=True), *[row(t, 2.6 - i * 1.15, "0", "red", w=3.4, h=0.65, x=-2.2, d=i * 6) for i, t in enumerate(["10", "100", "9"])], T("letter by letter:", 0, -1.6, "1.0", 0.55), T("1 comes before 9", 0, -2.5, "1.0", 0.65, "amber", d=10), B("sort -n", 2.2, 3.9, "1.1", (3.8, 1.1, 0.8), "green", mono=True, hot=["1.1"]), *[row(t, 2.6 - i * 1.15, "1.1", "green", w=3.4, h=0.65, x=2.2, d=i * 6) for i, t in enumerate(["9", "10", "100"])], T("n = numbers", 0, -4.0, "1.2", 0.65, "green")]),
  "Ten, one hundred, nine. Linux says, this is sorted. Is that a mistake?",
  "No! Sort reads like a dictionary, |letter by letter. And the letter one comes before the letter nine. |With minus N, it reads real numbers. |N for numeric. Now it's nine, ten, one hundred.")
END(L, "Numbers? Then sort with N.", "Numbers?", "sort -n")

L = reel(2, "15,841 results lost, and no error", "England 2020: count lines before and after with wc -l.", "15,841 test results vanished. No error")
L.scene("a", "How would you notice it?", dict(type="stage", acc="red", items=[B("sent", -2.3, 3.6, "0", (3.8, 1.4, 0.8), "blue", sub="long list"), P([[-0.4, 3.6, 0.2], [0, 3.7, 0.3], [0.4, 3.6, 0.2]], "0", "amber"), B("table", 2.3, 3.6, "0.1", (3.8, 1.4, 0.8), "red", sub="full: rest cut off", hot=["0.1"]), T("15,841 cases missing", 0, 1.6, "0.2", 0.7, "red"), row("wc -l   before", -0.2, "1.0", "green"), row("wc -l   after", -1.5, "1.0", "green", d=10), T("not the same? stop!", 0, -3.2, "1.1", 0.75, "amber")]),
  "England, autumn twenty twenty. Long lists of positive test results go into a table of an old file format. |It's full, and the rest is cut off. |Nearly sixteen thousand cases are missing, and there's no error. How would you notice it?",
  "|Count the lines before, and count them after. W C, minus L. |Not the same number? Stop, and ask. One small line in a script, and the loss is seen at once.")
END(L, "Whenever data moves, count it twice.", "Count before,", "count after")

L = reel(3, "The top 10 of anything", "sort | uniq -c | sort -nr | head", "One line makes a top 10 of anything")
L.scene("a", "How does it work?", dict(type="stage", acc="green", items=[*[B(t, 0, 3.9 - i * 1.6, a, (7.4, 1.3, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("sort", "same ones side by side", "0.1", "blue"), ("uniq -c", "count them", "0.2", "violet"), ("sort -nr", "biggest first", "0.3", "green"), ("head", "only the top", "0.4", "steel")])], T("pages, addresses, errors", 0, -2.6, "1.0", 0.62, "amber"), T("only the front changes", 0, -3.8, "1.1", 0.55, "soft")]),
  "This one line makes a top ten of anything. How does it work? |Sort puts the same ones side by side. |Uniq with C counts them. |Sort again, as numbers, the biggest first. |And head shows only the top.",
  "|Which page is visited most? Which address knocks most often? Which error comes every minute? |You only change what goes in at the front.")
END(L, "Sort, count, sort, head.", "sort | uniq -c", "sort -nr | head")

L = reel(4, "All quiet? Look again", "Password spraying: one address, many accounts. Count by another column.", "Each account: 1 wrong password. All quiet?")
L.scene("a", "Is everything fine?", dict(type="stage", acc="violet", items=[T("by account", 0, 4.4, "0", 0.55, "soft"), *[row(t, 3.4 - i * 1.05, "0", "green", w=5.4, d=i * 5) for i, t in enumerate(["1 asha", "1 ravi", "1 meena"])], T("by address", 0, -0.3, "1.0", 0.55, "soft"), row("203.0.113.7: 100 names", -1.4, "1.0", "red", w=8.4, hot=["1.0"]), T("password spraying", 0, -2.7, "1.1", 0.75, "red"), T("one password, many accounts", 0, -3.7, "1.1", 0.52, "soft", d=10)]),
  "You count the wrong passwords in your company. Only one for each account. Is everything fine?",
  "Count again, but now by address. |One single address has tried a hundred different names! |That's called password spraying. One common password, many accounts, and no account gets locked. The answer was in the log. It only needed another question.")
END(L, "The same log, another column, another truth.", "Same log,", "another column")

L = reel(5, "uniq counts wrong?", "uniq only compares with the line before. Sort first.", "3 times in the list. uniq says 1 and 2")
L.scene("a", "Why does it count wrong?", dict(type="stage", acc="violet", items=[*[row(t, 4.0 - i * 1.05, "0", "steel", w=3.4, h=0.6, x=-2.3, d=i * 5) for i, t in enumerate(["asha", "ravi", "asha", "asha"])], *[row(t, 4.0 - i * 1.05, "0.1", "red", w=3.8, h=0.6, x=2.3, d=i * 5) for i, t in enumerate(["1 asha", "1 ravi", "2 asha"])], T("it only sees the line before", 0, -0.9, "1.0", 0.58, "amber"), B("sort | uniq -c", 0, -2.3, "1.1", (7.4, 1.2, 0.8), "green", mono=True, hot=["1.1"]), T("3 asha     1 ravi", 0, -3.6, "1.1", 0.7, "green", mono=True, d=14)]),
  "Asha is in this list three times. But uniq says, |once, and then twice. Why does it count wrong?",
  "|Because it only compares every line with the line just before it. Ravi came in between, so Asha is new again. |Sort first. Then the same ones stand side by side, and the number is right.")
END(L, "Uniq only knows its neighbour. So sort first.", "sort first,", "then uniq")

L = reel(6, "Who is new on this server?", "comm -13 compares two sorted lists and shows only what is new.", "One new name on the server. Who made it?")
L.scene("a", "What is new?", dict(type="stage", acc="blue", items=[T("yesterday", -2.3, 4.4, "0", 0.5, "soft"), *[row(t, 3.5 - i * 1.0, "0", "steel", w=3.6, h=0.55, x=-2.3, d=i * 4) for i, t in enumerate(["asha", "meena", "ravi"])], T("today", 2.3, 4.4, "0", 0.5, "soft"), *[row(t, 3.5 - i * 1.0, "0", "steel", w=3.6, h=0.55, x=2.3, d=i * 4 + 6) for i, t in enumerate(["asha", "eve", "meena", "ravi"])], B("comm -13 old new", 0, -1.2, "1.0", (7.8, 1.2, 0.8), "green", mono=True, hot=["1.0"]), T("eve", 0, -2.6, "1.1", 1.1, "red", mono=True), T("who made this account?", 0, -3.9, "1.2", 0.58, "amber")]),
  "Every night, a server saves a sorted list of all its accounts. This is yesterday's, and this is today's. What's new?",
  "|Comm compares two sorted lists, and this option shows only the new lines. |Eve! |Who made this account? A colleague, or somebody who wants to come back at night? You can do the same with programs, and with open doors.")
END(L, "Know what's normal, and look at what's new.", "Know the normal,", "see the new")
