"""Reels for Linux 08, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "ls command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx08_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 8, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Is this folder empty?", "ls does not show names that start with a dot. ls -a shows them all.", "This folder is NOT empty")
L.scene("a", "Is this folder empty?", dict(type="stage", acc="red", items=[lap([cmd("ls", "0"), out("", "0.1"), cmd("ls -a", "1.0"), out(".  ..  .secret", "1.1", "#ff6b6b")], y=0.0, s=1.04, fs=66), T("empty?", 0, -2.8, "0.1", 0.9, "soft", until="1.1"), T("a name with a dot", 0, -2.8, "1.1", 0.75, "red")]),
  "You type L S, and |nothing comes back. Is this folder empty? Can you delete it?",
  "|Look again, with minus a. A means all. |There it is. A name that starts with a dot isn't shown. That's the whole trick.")
END(L, "Before you believe that a folder is empty, ask for all.", "Empty?", "ls -a")

L = reel(2, "Read this line in 30 seconds", "What every part of ls -l means: kind, rights, owner, size, time and name.", "This line looks scary. It is not.")
L.scene("a", "What does this line say?", dict(type="stage", acc="amber", items=[T("-rw-r--r-- asha 1572864 film.mp4", 0, 4.4, "0", 0.44, "white", mono=True), *[B(t, 0, 3.0 - i * 1.55, "0" if i == 0 else a, (7.8, 1.25, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, c, a) in enumerate([("-", "kind: a file.  d = a folder", "amber", "0.1"), ("rw-r--r--", "who may read, write, start", "violet", "0.2"), ("asha", "the owner", "blue", "1.0"), ("1572864", "size in bytes", "green", "1.1"), ("film.mp4", "the name", "green", "1.2")])]]),
  "L S, minus L, gives you lines like this. What do they say? |The first sign is the kind. Minus is a file, D is a folder. |The next nine say, who may read it, write it, or start it.",
  "|Then comes the owner. |Then the size in bytes, here one and a half megabytes. |And at the end, the name.")
END(L, "Kind, rights, owner, size, name. Now you can read it.", "Read it from", "left to right")

L = reel(3, "Hidden files were an accident", "A shortcut in early Unix: ls skipped every name that starts with a dot, not only . and ..", "Hidden files were an accident")
L.scene("a", "Who invented hidden files?", dict(type="stage", acc="violet", items=[B(".", 0, 3.6, "0", (5.4, 1.2, 0.8), "amber", mono=True, sub="this folder", hot=["0.1"]), B("..", 0, 2.0, "0", (5.4, 1.2, 0.8), "amber", mono=True, sub="the parent", hot=["0.1"]), B("starts with a dot?  skip", 0, -0.1, "0.2", (8.2, 1.4, 0.8), "violet", hot=["0.2"]), B(".secret", 0, -2.1, "1.0", (5.4, 1.2, 0.8), "red", mono=True, hot=["1.0"]), T("skipped too!", 0, -3.6, "1.0", 0.8, "red", d=12)]),
  "Who invented hidden files? Nobody. In early Unix, |every folder had these two entries, and somebody didn't want to see them in each list. So L S got one quick test. |Starts with a dot? Skip it.",
  "|But this test skips every name with a dot, not only these two. And so, files could be hidden. Rob Pike, who worked on early Unix, told this story.")
END(L, "One small shortcut, and the whole world still lives with it.", "One shortcut,", "50 years of dots")

L = reel(4, "Photos your gallery does not show", "An empty file with the name .nomedia tells Android to go past a folder.", "Photos your gallery does not show you")
L.scene("a", "Where are the pictures?", dict(type="stage", acc="blue", items=[dict(k="phone", pos=[0, 1.6, 0], s=0.95, at="0", until="0.1"), B("folder: stickers", 0, 3.6, "0.1", (7.4, 1.3, 0.8), "blue"), *[B("", -2.4 + i * 2.4, 1.9, "0.1", (1.9, 1.5, 0.5), c, d=i * 5) for i, c in enumerate(["amber", "green", "violet"])], B(".nomedia", 0, -0.1, "0.2", (7.4, 1.3, 0.8), "red", mono=True, sub="an empty file", hot=["0.2"]), T("Android goes past", 0, -1.9, "1.0", 0.75, "amber"), T("not locked, only not shown", 0, -3.2, "1.1", 0.58, "green")]),
  "Your Android phone holds pictures that the gallery never shows. Why? |Some apps store hundreds of small pictures. And they put |one empty file next to them. Dot, nomedia.",
  "|Android sees this name, and goes past the whole folder. But the pictures are not locked. |Every file manager can find them.")
END(L, "Not shown is not the same as protected.", "Hidden is not", "protected")

L = reel(5, "The folder 4,500 websites forgot", "A .git folder on a public website can show old code and keys. Look with ls -a before you publish.", "4,500 big websites forgot this folder")
L.scene("a", "What did they forget?", dict(type="stage", acc="red", items=[*[B(n, 0, 3.6 - i * 1.5, "0", (6.4, 1.1, 0.8), "green", mono=True, d=i * 5) for i, n in enumerate(["index.html", "style.css"])], B(".git", 0, 0.5, "0.1", (6.4, 1.2, 0.8), "red", mono=True, hot=["0.1"]), T("every old version of the code", 0, -0.9, "0.2", 0.55, "red"), T("4,500 of 1 million", 0, -2.2, "1.0", 0.75, "amber"), B("$ ls -a", 0, -3.8, "1.1", (6.4, 1.2, 0.8), "steel", mono=True, hot=["1.1"])]),
  "A programmer copies a website to the server. L S showed two files. What did he not see? |Dot git. In it, |a tool keeps every old version of the code, sometimes with passwords.",
  "|Truffle Security checked one million popular websites. On about four thousand five hundred, this folder was open. So before you publish, |look with minus a, and tell the server to refuse this folder.")
END(L, "What you don't see, you still publish.", "Before you publish:", "ls -a")

L = reel(6, "Full of films, but only 4096?", "ls -l shows the size of the folder's list, not of the files in it. du -sh shows the whole size.", "Full of films, but only 4096 bytes?")
L.scene("a", "Why only 4096?", dict(type="stage", acc="green", items=[B("drwxr-xr-x  4096  films", 0, 3.6, "0", (8.4, 1.3, 0.8), "steel", mono=True, h=0.5), T("4096 bytes?", 0, 2.1, "0.1", 0.85, "red"), B("folder = a list", 0, 0.4, "1.0", (7.4, 1.3, 0.8), "amber", hot=["1.0"]), T("4096 = the size of the list", 0, -0.9, "1.0", 0.55, "amber", d=12), B("$ du -sh films", 0, -2.8, "1.1", (7.4, 1.3, 0.8), "green", mono=True, hot=["1.1"])]),
  "This folder is full of films. But the long list says, |four thousand ninety six bytes. Is Linux wrong?",
  "|No. A folder isn't a box, it's a list of names. And this is the size of the list. For everything inside, |type D U, minus S H. Disk usage.")
END(L, "A folder doesn't hold your files. It holds their names.", "A folder is", "a list of names")
