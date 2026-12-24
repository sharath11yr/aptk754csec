"""Linux 12 - cat, less, head, tail: four ways to look into a file, and what each one really reads."""
from lesson import Lesson
L = Lesson(__file__, "lx12", "cat, less, head, tail", dict(
  title="cat, less, head, tail: Read Any File in the Terminal | Linux for Cyber Security 12",
  playlist="Linux for Cyber Security",
  description="""A log file with a million lines, and you need only the last two. One command reads everything. Another one jumps to the end, and is done at once. In this lesson you learn four ways to look into a file, and what each of them really does on the disk.

In this lesson:
- cat: pour out the whole file, and why it has this name
- less: read page by page, search, and leave with q
- head and tail: only the beginning, only the end
- How tail finds the end without reading the rest
- tail -f: watch a file while it grows
- Real applications: a log that you watch live, a picture that is a program, and a log that lies to your screen
- Four common doubts, and three practice questions

Commands in this lesson: cat, cat -n, cat -v, less, head -n, tail -n, tail -f, file

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["1,000,000", "LINES?"], items=[dict(k="block", t="$ cat", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="$ tail", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "cat command", "less command", "head and tail", "tail -f", "linux commands", "linux for beginners", "read log files", "learn linux", "cyber security course"]))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=k.pop("p", P), at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)



clean = lambda f: (lambda *a, **k: f(*a, **{x: y for x, y in k.items() if y is not None}))
T, B, G = clean(T), clean(B), clean(G)

page = lambda x, y, n, at="0", c="steel", w=4.6, step=2, gap=0.52, **k: [B("", x, y - i * gap, at, (w, 0.36, 0.5), c, d=i * step, **k) for i in range(n)]
L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("web server", -5.0, 2.8, "0", (5.4, 1.3, 0.9), "red", sub="stopped at 2 in the night"), B("access.log", 3.8, 2.8, "0.1", (6.4, 1.3, 0.9), "amber", mono=True, sub="1,000,000 lines"), *page(3.8, 1.5, 6, "0.1", w=6.0), B("", 3.8, -1.75, "0.2", (6.0, 0.5, 0.6), "green", hot=["0.2"]), T("the answer", -1.9, -1.75, "0.2", 0.6, "green"), T("how do you get there?", -5.0, 0.6, "1.0", 0.55)]),
  "It's two in the night, and a web server has stopped. The reason is written in |a log file. A file with one million lines. And you need only |the last two.",
  "|Do you scroll? No. Somebody who knows Linux has the answer in one second. Today you learn four small commands, and you'll see that they do very different things inside.")
L.scene("title", "", dict(type="title", text="cat, less, head, tail", n=12, at="0.1"),
  "Lesson twelve. |Look into a file.")
L.scene("cat", "cat: pour it all out", dict(type="stage", acc="blue", items=[
    lap([cmd("cat notes.txt", "0.1", p="$"), line("buy milk", "0.2", color="green"), line("call Ravi", "0.2", d=8, color="green"), line("learn Linux", "0.2", d=16, color="green")], x=-3.4, s=1.15, fs=60),
    B("a", 3.8, 2.8, "1.0", (2.6, 1.3, 0.8), "blue", mono=True), B("b", 7.0, 2.8, "1.0", (2.6, 1.3, 0.8), "violet", mono=True, d=6), W([[3.8, 2.0, 0.1], [4.2, 1.3, 0.1], [5.0, 0.9, 0.1]], "1.1", "blue"), W([[7.0, 2.0, 0.1], [6.6, 1.3, 0.1], [5.8, 0.9, 0.1]], "1.1", "violet"), B("a then b", 5.4, 0.2, "1.1", (5.0, 1.3, 0.8), "green", hot=["1.1"]), T("concatenate", 5.4, -1.3, "1.0", 0.6, "amber")]),
  "The first one is called cat. You type |cat, and a name. And the |whole text is on your screen. Cat opens the file, reads it from the first to the last byte, and writes it out. Nothing else.",
  ("Why cat? It has nothing to do with animals. It comes from |concatenate, to chain together. Give it two files, and |it writes one after the other. Looking at one file is only the simplest case.", "cat = everything, at once"))
L.scene("flood", "When cat is the wrong tool", dict(type="stage", acc="red", items=[
    lap([cmd("cat big.log", "0", p="$"), *[line(f"line {n}", "0.1", d=6 + i * 4, color="soft") for i, n in enumerate([999995, 999996, 999997, 999998, 999999, 1000000])]], x=-3.2, s=1.2, fs=56), T("1,000,000 lines", 5.8, 2.4, "0.1", 0.6, "red"), T("Ctrl + C  stops it", 5.8, 0.9, "0.2", 0.6, "green"), T("cat reads all of it", 5.8, -0.6, "1.0", 0.5, "amber")]),
  "But try it with a big file, and |the lines rush past you, like a film that's much too fast. |Control C stops it.",
  "Cat isn't stupid. |It does exactly what you said. Everything. So for a long file, you need somebody who shows you one page, and waits.")
L.scene("less", "less: page by page", dict(type="stage", acc="green", items=[
    *page(-4.6, 3.6, 13, "0", w=6.0, gap=0.45, step=1), dict(k="block", t="", pos=[-4.6, 2.8, 0.5], size=[6.8, 2.0, 0.3], color="green", glass=True, at="0.1", to=[dict(at="1.1", pos=[-4.6, 0.6, 0.5], len=20), dict(at="1.3", pos=[-4.6, -1.0, 0.5], len=20)]), T("big.log", -4.6, 4.1, "0", 0.5, "white", mono=True), T("more", 4.8, 3.0, "0", 1.0, "amber", mono=True, until="1.1"), T("page by page, only forward", 4.8, 2.0, "0", 0.46, until="1.1", d=10), T("less", 4.8, 0.4, "0", 1.0, "green", mono=True, until="1.1", d=20), T("the new one: back, too", 4.8, -0.6, "0", 0.46, until="1.1", d=30), T("only this part is on the screen", -4.6, -2.6, "0.1", 0.42, "green"),
    *[B(t, 3.0, 3.0 - i * 1.4, a, (2.8, 1.1, 0.8), c, mono=True, hot=[a]) for i, (t, a, c) in enumerate([("space", "1.1", "blue"), ("b", "1.2", "blue"), ("/error", "1.3", "amber"), ("q", "1.4", "red")])], *[T(t, 6.6, 3.0 - i * 1.4, a, 0.48) for i, (t, a) in enumerate([("next page", "1.1"), ("back", "1.2"), ("search", "1.3"), ("quit", "1.4")])]]),
  "Its name is less. A strange name, and a joke. There was an older program called more. It showed the text page by page, but in the beginning, you couldn't go back. The new one could do more, so it's called less. Less |opens a window on the file. It doesn't have to read the whole file first, so it opens a giant file at once.",
  ("You need only four keys. |Space, the next page. |B, back. |A slash and a word, search. And |Q, quit. Many beginners are trapped in there, because they don't know the Q. Now you do.", "less: space, b, / and q"))
L.scene("ht", "head and tail", dict(type="stage", acc="amber", items=[
    T("access.log", 0, 4.15, "0", 0.5, "white", mono=True), T("I need only a small part", 0, -2.75, "0", 0.46, "soft"), *page(0, 3.5, 2, "0", "steel", 6.4, until="0.1"), *page(0, 3.5, 2, "0.1", "blue", 6.4), *page(0, 2.46, 8, "0", "steel", 6.4), *page(0, -1.7, 2, "0", "steel", 6.4, until="0.2"), *page(0, -1.7, 2, "0.2", "green", 6.4), B("head", -6.2, 3.2, "0.1", (4.0, 1.3, 0.9), "blue", mono=True, hot=["0.1"]), B("tail", 6.2, -1.9, "0.2", (4.0, 1.3, 0.9), "green", mono=True, hot=["0.2"]), T("10 lines,", 6.2, 2.9, "1.0", 0.5), T("if you say nothing", 6.2, 2.1, "1.0", 0.42, "soft"), T("head -n 2", -6.2, 1.7, "1.1", 0.6, "blue", mono=True), T("tail -n 2", 6.2, -0.4, "1.1", 0.6, "green", mono=True)]),
  "And if you need only a small part? A file has a |head, that's the beginning. And it has a |tail, that's the end. The commands have exactly these names.",
  ("|Without a number, you get ten lines. |With minus N and a number, as many as you want. For a log, the end is the interesting part. There, the newest things are written.", "head = the first lines,   tail = the last lines"))
L.scene("jump", "How tail finds the end so fast", dict(type="stage", acc="green", items=[
    *[B("", -7.0 + i * 1.0, 2.2, "0", (0.88, 1.6, 0.7), "steel", d=i) for i in range(15)], *[B("", -7.0 + i * 1.0, 2.2, "0.1", (0.88, 1.6, 0.72), "red", d=i * 7, until="1.0") for i in range(15)], T("access.log   12 MB", 0, 3.6, "0", 0.6, "white", mono=True, until="1.1"), T("cat: 12 MB, every byte", 0, 0.7, "0.1", 0.6, "red", until="1.0"),
    W([[-7.0, 3.3, 0.2], [0, 4.0, 0.5], [6.8, 3.3, 0.2]], "1.1", "green", len=14), B("", 7.0, 2.2, "1.2", (0.88, 1.6, 0.74), "green", hot=["1.2"]), T("tail: jump to the end, read 2 KB", 0, 0.7, "1.1", 0.6, "green"), T("the size is on the card", 0, -0.8, "1.3", 0.55, "amber")]),
  "Look at how they work inside. I tested it with a log of twelve megabytes. Cat |reads every single byte, from the first to the last.",
  ("And tail? It asks the kernel, |put me at the end. Then it goes |a small step back, reads two kilobytes, and counts the lines from behind. How does it know where the end is? |The size is written on the card of the file. You saw it in lesson eight.", "tail does not read the million lines before"))
L.scene("follow", "tail -f: watch it live", dict(type="stage", acc="blue", items=[
    lap([cmd("tail -f access.log", "0", p="$"), line("GET /index.html  200", "0.1", d=16, color="green"), line("GET /cart        200", "0.2", color="green"), line("GET /pay         500", "0.3", color="red", hl="0.3")], x=-3.2, s=1.2, fs=56), T("f = follow", 6.0, 2.4, "1.0", 0.75, "amber"), T("sleeps until something is new", 5.6, 0.9, "1.1", 0.4, "soft"), T("Ctrl + C  to leave", 6.0, -0.5, "1.2", 0.55, "red")]),
  "And now my favourite. |Tail, minus f. It shows the last lines, and then it doesn't stop. |A new line in the file, and it's on your screen. |And another one. You see what the server is doing, at this moment.",
  "|F means follow. It doesn't cost much, because |it only wakes up when something new is written. |With control C, you leave.")

L.scene("app1", "Real application 1: the first minutes of a sale", dict(type="stage", acc="green", items=[
    B("new version", -5.6, 3.0, "0", (5.0, 1.3, 0.9), "blue"), B("container: shop", 0.8, 3.0, "0.1", (6.0, 1.3, 0.9), "violet"), W([[-3.0, 3.0, 0], [-2.6, 3.1, 0.1], [-2.3, 3.0, 0]], "0.1", "green"), B("$ docker logs --follow shop", 0, 1.2, "0.2", (12.0, 1.2, 0.9), "steel", mono=True, hot=["0.2"]),
    *[T(t, 0, 0.0 - i * 0.85, a, 0.5, c, mono=True) for i, (t, a, c) in enumerate([("order 1041  ok", "0.3", "green"), ("order 1042  ok", "0.3", "green"), ("order 1043  payment error", "1.0", "red")])], T("back to the old version", 6.0, 3.0, "1.1", 0.42, "amber")]),
  "Application one. A shop brings out a new version, just before a big sale. Today, many programs run |in containers. You'll learn about them later. And what do the engineers open first? |This. Docker logs, with follow. The same idea as tail minus f, and even the same letter. They sit there and |watch the orders come in.",
  "|One error in red, and then many. After thirty seconds they decide, |back to the old version. Without the live log, they'd have heard it from angry customers.")
L.scene("app2", "Real application 2: the picture that is a program", dict(type="stage", acc="red", items=[
    B("photo.jpg", -5.0, 2.8, "0", (5.8, 1.4, 0.9), "blue", mono=True, sub="uploaded by a visitor"), B("the first bytes", 3.4, 3.4, "0.1", (6.0, 0.9, 0.8), "steel"), *[B(a_, 1.0, 2.1 - i * 1.25, a, (3.6, 1.0, 0.8), c, mono=True, hot=[a]) for i, (a_, a, c) in enumerate([("FF D8 FF", "0.2", "green"), ("%PDF", "0.3", "green"), ("7F E L F", "0.4", "red")])], *[T(t, 5.8, 2.1 - i * 1.25, a, 0.5) for i, (t, a) in enumerate([("a real photo", "0.2"), ("a PDF", "0.3"), ("a Linux program!", "0.4")])], B("$ file photo.jpg", -4.0, -1.6, "1.1", (7.6, 1.2, 0.9), "green", mono=True, hot=["1.1"]), T("ELF ... executable", 4.0, -1.6, "1.1", 0.55, "red", mono=True, d=14)]),
  "Application two. A visitor uploads a picture to a website. The name says, photo, dot J P G. But a name can be anything. The truth is in |the head of the file, in its first bytes. |A photo in this format begins with these three. |A P D F begins with, percent, P D F. And |a Linux program begins with, E L F.",
  ("So a security engineer, or a good upload page, doesn't trust the name. |The command file reads the first bytes, and tells you what it really is.", "Don't trust the name. Read the head"))
L.scene("app3", "Real application 3: a log that lies", dict(type="stage", acc="violet", items=[
    lap([cmd("cat app.log", "0.1", p="$"), line("all is fine", "0.1", d=14, color="green"), line("", "1.0"), cmd("cat -v app.log", "1.1", p="$"), line("login failed ...^[[2K^Mall is", "1.2", color="red"), line("fine", "1.2", color="red")], x=-3.0, s=1.2, fs=50), T("cat sends every byte", 6.0, 2.6, "0.2", 0.46, "amber"), T("some bytes are orders:", 6.0, 1.5, "0.2", 0.46, d=8), T("clear this line", 6.0, 0.6, "0.3", 0.5, "red"), T("-v = visible", 6.0, -0.9, "1.1", 0.6, "green")]),
  "Application three. You look into a log with cat, and |you read, all is fine. But it's not true. Cat sends |every byte to the terminal, and some bytes are not letters. They're orders for the terminal. Like, |clear this line. An attacker can write such bytes into a log, to hide what happened.",
  ("At the security conference Black Hat, in twenty twenty three, a researcher showed how far this trick goes. How do you see the truth? |Cat, minus V. V for visible. |Now the hidden orders are shown as normal signs. Less does the same by default.", "Unknown file? Use less, or cat -v"))

L.doubts(
  ("I'm stuck in less. How do I get out?", [B("q", 0, 2.0, "0.1", (3.0, 2.4, 1.1), "red", mono=True, h=1.4, hot=["0.1"]), T("quit", 0, 0.1, "0.1", 0.8, "red"), T("man pages open in less, too", 0, -1.4, "0.2", 0.6, "green")], "red",
    ("I'm stuck, and nothing works! |Press Q. |You'll see less very often, because the manual pages use it, too. The same four keys work there.", "")),
  ("My screen is full of strange signs", [B("$ cat photo.jpg", -4.4, 2.6, "0", (7.6, 1.3, 0.9), "red", mono=True), T("bytes that are not text", -4.4, 1.2, "0.1", 0.5, "amber"), B("$ reset", 4.6, 2.6, "0.2", (6.0, 1.3, 0.9), "green", mono=True, hot=["0.2"]), T("type it blind, then Enter", 4.6, 1.2, "0.2", 0.48, "green")], "amber",
    ("My screen is full of strange signs, and even my typing looks wrong. |You've used cat on something that isn't text. Your computer isn't broken. |Type reset, even if you can't read it, and press enter.", "")),
  ("Does cat change the file?", [B("cat", -5.0, 2.2, "0", (3.6, 1.5, 0.9), "blue", mono=True), W([[-3.1, 2.2, 0], [-1.6, 2.5, 0.1], [0.0, 2.2, 0]], "0.1", "green"), B("notes.txt", 3.0, 2.2, "0.1", (5.6, 1.5, 0.9), "green", mono=True, sub="only reading", hot=["0.1"]), T("cat a > b   writes!", 0, -0.4, "0.2", 0.7, "red", mono=True)], "blue",
    ("Can cat change my file? |No, it only reads. But be careful with this sign, |the arrow to the right. It writes into a file. That's the topic of lesson seventeen.", "")),
  ("cat or less: which one, when?", [B("cat", -5.6, 2.4, "0.1", (4.4, 1.6, 0.9), "blue", mono=True, sub="fits on one screen", hot=["0.1"]), B("less", 0, 2.4, "0.2", (4.4, 1.6, 0.9), "green", mono=True, sub="long, or unknown", hot=["0.2"]), B("tail", 5.6, 2.4, "0.3", (4.4, 1.6, 0.9), "amber", mono=True, sub="logs", hot=["0.3"])], "green",
    ("Which one should I take? |Short text, cat. |Long, or you don't know it, less. |A log, tail. That's all.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("the last 5 lines of app.log", 0, 2.8, "0", 0.8, until="1.0"), B("$ tail -n 5 app.log", 0, 0.8, "0.1", (10.0, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    T("a text with 300 pages: find  password", 0, 2.8, "1", 0.65, until="2.0"), B("less,  then  /password", 0, 0.8, "1.1", (11.0, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    lap([cmd("head -n 1 a", "2", p="$"), line("one", "2", d=16, color="blue"), cmd("cat a b", "2.1", p="$"), line("one", "2.1", d=12, color="green"), line("two", "2.1", d=16, color="green"), line("four", "2.1", d=20, color="violet")], at="2", x=0, s=1.2, fs=58)]),
  "Your turn. Question one. You want the last five lines of a log. |Tail, minus N, five.",
  "Question two. A very long text, and you look for one word. |Open it with less, then a slash, and the word.",
  "Question three. File a has two lines, file b has one. What does cat a, b, show? |Three lines. First all of a, then all of b. Chained together.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="cat", color="blue", at="0.1", lines=["everything", "at once"]), dict(big="less", color="green", at="0.2", lines=["page by page,", "q to quit"]), dict(big="head", color="violet", at="0.3", lines=["the beginning"]), dict(big="tail", color="amber", at="0.4", lines=["the end,", "-f: live"])]),
  "Let us put it together. |Cat pours out everything. |Less shows you a page, and waits. |Head shows the beginning. |And tail shows the end, or follows it live.",
  "Now open a log on your own machine with less. Search for a word, and leave with Q.")
L.scene("end", "", dict(type="end", next="nano and vim: write in the terminal"),
  "Now you can read every file. But how do you change one, on a server without a window and without a mouse? There are two famous programs, and one of them has trapped millions of people. That's the next video. See you there.")
L.save()
