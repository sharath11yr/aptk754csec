"""Reels for Linux 12, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "tail command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx12_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 12, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

page = lambda y, n, at="0", c="steel", w=7.0, step=2, gap=0.55, **k: [B("", 0, y - i * gap, at, (w, 0.38, 0.5), c, d=i * step, **k) for i in range(n)]
L = reel(1, "1 million lines. You need the last 2", "tail jumps to the end of a file and reads only a small piece.", "1 million lines, and you need the last 2")
L.scene("a", "How do you get there?", dict(type="stage", acc="green", items=[B("access.log", 0, 4.0, "0", (7.6, 1.2, 0.8), "amber", mono=True, sub="1,000,000 lines"), *page(2.8, 7, "0"), *page(2.8, 7, "0.1", "red", step=8, until="1.0"), B("", 0, -1.05, "1.1", (7.0, 0.42, 0.6), "green", hot=["1.1"]), T("cat: reads every byte", 0, -2.2, "0.1", 0.65, "red", until="1.0"), B("tail -n 2 access.log", 0, -2.4, "1.0", (8.4, 1.2, 0.8), "green", mono=True, h=0.55), T("the size is on the file's card", 0, -3.8, "1.2", 0.52, "amber")]),
  "A log file has one million lines, and you need only the last two. With cat, |Linux reads every byte, and everything rushes past you.",
  "|Take tail. It doesn't read the million lines at all. |It jumps to the end, and reads a small piece backwards. |How does it know where the end is? The size of the file is written on its card.")
END(L, "For a log, look at the end first.", "The newest lines:", "tail")

L = reel(2, "Stuck in less? Press this key", "less: space for the next page, b for back, / to search, q to quit.", "Stuck in this screen? Press ONE key")
L.scene("a", "How do you get out?", dict(type="stage", acc="red", items=[lap([x for x in [out("LS(1)     User Commands", "0", "soft"), out("NAME  ls - list", "0", "soft"), out(":", "0.1", "#f2b24a")]], y=1.6, s=0.95, fs=60, title="less"), B("q", 0, -2.6, "1.0", (2.8, 2.0, 1.0), "red", mono=True, h=1.2, until="1.1", hot=["1.0"]), *[B(t, -2.9 + (i % 2) * 5.0, -1.9 - (i // 2) * 1.5, "1.1", (3.0, 1.1, 0.8), c, mono=True, sub=u, d=i * 12) for i, (t, u, c) in enumerate([("space", "next page", "blue"), ("b", "back", "blue"), ("/word", "search", "amber"), ("q", "quit", "red")])]]),
  "You open a manual page, and suddenly nothing works. No prompt, only |two dots at the bottom. Control C doesn't help. How do you get out?",
  "|Press Q. Quit. You were in a program called less. It shows a long text page by page. |Space, the next page. B, back. A slash and a word, search.")
END(L, "Four keys, and you're never trapped again.", "Stuck?", "Press q")

L = reel(3, "The picture that is a program", "The first bytes of a file show what it really is. The command file reads them.", "This photo is NOT a photo")
L.scene("a", "How do you find out?", dict(type="stage", acc="red", items=[B("photo.jpg", 0, 3.8, "0", (7.0, 1.3, 0.8), "blue", mono=True, sub="uploaded by a visitor"), *[B(t, 0, 2.0 - i * 1.45, a, (7.6, 1.2, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("FF D8 FF", "a real photo", "0.1", "green"), ("%PDF", "a PDF", "0.2", "green"), ("7F E L F", "a Linux program", "0.3", "red")])], B("file photo.jpg", 0, -2.8, "1.0", (7.6, 1.2, 0.8), "green", mono=True, hot=["1.0"]), T("don't trust the name", 0, -4.1, "1.1", 0.6, "amber")]),
  "A visitor uploads this picture. Is it really a picture? Look at its first bytes. |A photo in this format starts like this. |A P D F starts with P D F. And this one starts with |E L F. That's a Linux program!",
  "|The command file reads the first bytes, and tells you the truth. |A name can be anything. So a good upload page never trusts it.")
END(L, "The name is only a label. The first bytes tell the truth.", "Not the name,", "the first bytes")

L = reel(4, "This log lies to you", "Some bytes are orders for the terminal and can hide a line. cat -v and less make them visible.", "This log file is lying to you")
L.scene("a", "How can a text lie?", dict(type="stage", acc="violet", items=[lap([cmd("cat app.log", "0"), out("all is fine", "0.1", "#4fd6a8"), out("", "1.0"), cmd("cat -v app.log", "1.0"), out("login failed^[[2K^M", "1.1", "#ff6b6b"), out("all is fine", "1.1", "#ff6b6b")], y=0.4, s=1.04, fs=58), T("hidden order: clear this line", 0, -2.6, "0.2", 0.55, "red"), T("-v = visible", 0, -3.8, "1.0", 0.75, "green")]),
  "You read a log file, and it says, |all is fine. But it isn't. Some bytes in it are not letters. |They're orders for your terminal, like, clear this line. So the bad line disappears before you see it.",
  "|Type cat, minus V. V for visible. |Now the hidden orders are normal signs, and there's the truth. A login has failed. The program less shows them, too.")
END(L, "An unknown file? Look at it with less.", "Unknown file:", "less or cat -v")

L = reel(5, "Watch a server live", "tail -f follows a file and shows every new line at once.", "Watch a server work, live")
L.scene("a", "How do you see it live?", dict(type="stage", acc="blue", items=[lap([cmd("tail -f access.log", "0.1"), out("GET /index    200", "0.2", "#4fd6a8"), out("GET /cart     200", "0.3", "#4fd6a8"), out("GET /pay      500", "1.0", "#ff6b6b")], y=0.8, s=1.04, fs=58), T("f = follow", 0, -2.2, "0.1", 0.8, "amber"), T("500: the payment fails!", 0, -3.6, "1.1", 0.65, "red")]),
  "People are buying in your shop right now. Do you want to see it? |Tail, minus F. F means follow. |Somebody opens the page. |Somebody looks at the cart. Every new line appears at once.",
  "|And there, number five hundred. |The payment fails. You see it in the same second, and not in the evening, from angry customers.")
END(L, "Follow the log, and you see problems first.", "Live log:", "tail -f")

L = reel(6, "Why is it called cat?", "cat comes from concatenate, to chain together.", "Why is this Linux command called cat?")
L.scene("a", "Why cat?", dict(type="stage", acc="amber", items=[T("cat", 0, 4.0, "0", 1.3, "amber", mono=True), T("con cat enate", 0, 2.5, "0.1", 0.85, "green"), B("a", -2.2, 0.8, "0.2", (3.2, 1.3, 0.8), "blue", mono=True), B("b", 2.2, 0.8, "0.2", (3.2, 1.3, 0.8), "violet", mono=True, d=6), P([[-2.2, 0.0, 0.1], [-1.6, -0.6, 0.1], [-0.8, -1.0, 0.1]], "1.0", "blue"), P([[2.2, 0.0, 0.1], [1.6, -0.6, 0.1], [0.8, -1.0, 0.1]], "1.0", "violet"), B("a then b", 0, -1.8, "1.0", (6.4, 1.3, 0.8), "green", hot=["1.0"]), T("one file: only the simplest case", 0, -3.4, "1.1", 0.5, "soft")]),
  "Everybody uses this command to read a file. But why is it called cat? It has nothing to do with animals. |It comes from concatenate. To chain things together. |Give it two files.",
  "|And it writes one after the other, like two parts of a chain. |If you give it only one file, it just shows you this one. That's how most people know it.")
END(L, "Cat chains files together. Reading one is only the simplest case.", "cat =", "chain together")
