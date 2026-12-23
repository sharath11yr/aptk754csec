"""Reels for Linux 21, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "sed command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx21_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 21, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Hide 50,000 addresses with one line", "sed replaces the last part of every IP address with 0.", "50,000 private addresses. One line hides them")
L.scene("a", "How do you hide them all?", dict(type="stage", acc="blue", items=[*[row(t, 4.0 - i * 1.1, "0", "red", w=6.8, h=0.6, d=i * 5, until="1.1") for i, t in enumerate(["203.0.113.77", "198.51.100.23", "192.0.2.145"])], *[row(t, 4.0 - i * 1.1, "1.1", "green", w=6.8, h=0.6, d=i * 6) for i, t in enumerate(["203.0.113.0", "198.51.100.0", "192.0.2.0"])], T("(three groups)  remember", 0, -0.2, "1.0", 0.55, "amber"), T("last group: 0", 0, -1.3, "1.1", 0.7, "green"), T("sed -E 's/(...)\\.[0-9]+/\\1.0/g'", 0, -2.8, "1.2", 0.46, mono=True), T("then look at the result", 0, -4.0, "1.3", 0.55, "soft")]),
  "You have to give your log to somebody else. But in fifty thousand lines, there are the addresses of your visitors. How do you hide them all?",
  "Sed can do it. |It remembers the first three groups of every address, |and writes a zero in the place of the last one. |One line of typing. |And before you send it, look at the result.")
END(L, "Give away only what the other side needs.", "Hide it", "before you send it")

L = reel(2, "The letter that was forgotten", "Without g, sed changes only the first match in every line.", "One missing letter, and the data is still there")
L.scene("a", "What went wrong?", dict(type="stage", acc="red", items=[row("asha calls asha", 3.8, "0", "steel", h=0.6), B("s/asha/user/", 0, 2.1, "0.1", (7.6, 1.2, 0.8), "red", mono=True), T("user calls asha", 0, 0.8, "0.1", 0.75, "red", mono=True, d=14), T("only the first in every line", 0, -0.5, "1.0", 0.56, "amber"), B("s/asha/user/g", 0, -2.1, "1.1", (7.6, 1.2, 0.8), "green", mono=True, hot=["1.1"]), T("user calls user", 0, -3.4, "1.1", 0.75, "green", mono=True, d=14)]),
  "You want to hide a name in a text, and put user in its place. But look at the result. |One name is still there! What went wrong?",
  "|Sed only changes the first one in every line, and goes on. |With a G at the end, for global, it changes all of them. One letter decides if private data is really hidden.")
END(L, "G for global. And always check the result.", "Don't forget", "the g")

L = reel(3, "Which computer sent 48 GB at night?", "awk adds up the bytes for every computer.", "The computer at the printer sent 48 GB at night")
L.scene("a", "How do you find it?", dict(type="stage", acc="red", items=[row("printer-pc  5120", 4.0, "0", "steel", w=7.4), row("asha        800", 2.95, "0", "steel", w=7.4, d=5), row("printer-pc  9100", 1.9, "0", "steel", w=7.4, d=10), B("{ sum[$1] += $2 }", 0, 0.2, "1.0", (8.2, 1.2, 0.8), "violet", mono=True, sub="one counter for each", hot=["1.0"]), T("printer-pc  48 GB", 0, -1.6, "1.1", 0.8, "red", mono=True), T("asha  0.9 GB", 0, -2.7, "1.1", 0.6, "green", mono=True, d=8), T("why? ask this one first", 0, -4.0, "1.2", 0.56, "amber")]),
  "Example. A firewall writes down which computer sent how many bytes. Millions of lines. Somebody carried data out at night. How do you find the computer?",
  "Awk makes |one counter for every computer, and adds up all its lines. |Then the biggest one stands on top. |The small computer next to the printer, forty eight gigabytes! It may be a backup. But you know whom to ask first.")
END(L, "Add it up, and the big one stands out.", "Add it up,", "see the big one")

L = reel(4, "grep, sed or awk?", "grep finds lines, sed changes text, awk works with columns.", "grep, sed, awk: which one do you need?")
L.scene("a", "Which one do you need?", dict(type="stage", acc="violet", items=[*[B(t, 0, 3.6 - i * 2.0, a, (7.4, 1.6, 0.8), c, mono=True, sub=u, hot=[a], h=0.85) for i, (t, u, a, c) in enumerate([("grep", "find lines", "0.1", "blue"), ("sed", "change text", "0.2", "amber"), ("awk", "columns and sums", "0.3", "green")])], T("grep | sed | awk", 0, -2.4, "1.0", 0.75, mono=True), T("friends in one line", 0, -3.5, "1.0", 0.55, "soft", d=10)]),
  "Three famous tools. Which one do you need? |You want to find lines? Grep. |You want to change the text? Sed. |You want to work with columns, or add numbers? Awk.",
  "|And they're friends. Grep takes the right lines, sed cleans them, and awk adds them up. All in one line, connected with pipes.")
END(L, "Find, change, calculate.", "grep: find", "sed: change")

L = reel(5, "Change 100 servers without fear", "Test server first, diff, then all, and keep a .bak copy.", "One line changes 100 servers. Scary?")
L.scene("a", "How do professionals do it?", dict(type="stage", acc="green", items=[B("sed -i.bak 's/old/new/'", 0, 4.0, "0", (8.6, 1.2, 0.8), "green", mono=True, h=0.55), *[B(t, 0, 2.2 - i * 1.5, a, (7.6, 1.2, 0.8), c, hot=[a]) for i, (t, a, c) in enumerate([("1  one test server", "1.0", "blue"), ("2  compare: diff", "1.1", "amber"), ("3  all the others", "1.2", "green")])], T("config.bak = the way back", 0, -3.0, "1.3", 0.58, "violet")]),
  "With one line of sed, you can change the config file on a hundred servers. And with one mistake, you can break a hundred servers. How do professionals do it?",
  "|First, only on one test server. |Then they compare the old and the new file. |Only then come all the others. |And with the ending bak, sed keeps the old file. That's the way back.")
END(L, "A fast tool needs a slow start.", "Fast tool,", "slow start")

L = reel(6, "Why single quotes for awk?", "In double quotes the shell replaces $1 before awk sees it.", "awk prints the whole line? It's the quotes")
L.scene("a", "Why does it print everything?", dict(type="stage", acc="amber", items=[B('awk "{print $1}"', 0, 3.6, "0", (8.0, 1.3, 0.8), "red", mono=True, h=0.62), T("the shell takes $1 first", 0, 2.1, "1.0", 0.56, "red"), T("awk gets:  {print }", 0, 1.1, "1.1", 0.6, mono=True), T("= print the whole line", 0, 0.2, "1.1", 0.5, "soft", d=10), B("awk '{print $1}'", 0, -1.8, "1.2", (8.0, 1.3, 0.8), "green", mono=True, h=0.62, hot=["1.2"]), T("shell: hands off", 0, -3.2, "1.2", 0.6, "green", d=12)]),
  "You only want the first column, but awk prints the whole line. Why does it print everything? You've written it right. Nearly.",
  "In double quotation marks, |the shell reads the dollar first, and replaces it with nothing. |So awk only gets, print. And that means the whole line. |Take single ones. Then the shell keeps its hands off.")
END(L, "Programs for awk and sed go into single quotes.", "' '  =  shell,", "hands off")
