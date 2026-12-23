"""Reels for Linux 07, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "cd command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx07_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 7, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

me = lambda x, y, at="0", to=None, **k: dict(k="person", pos=[x, y, 0.9], at=at, color="blue", s=k.pop("s", 0.75), **({"to": to} if to else {}), **k)
N = {"/": (0, 4.0), "home": (-2.0, 2.0), "etc": (2.4, 2.0), "asha": (-2.0, 0.0), "notes": (-2.0, -2.0)}
def tree(at="0", hot={}, **k):
    return [*[P([[N[a][0], N[a][1] - 0.5, 0], [(N[a][0] + N[b][0]) / 2, (N[a][1] + N[b][1]) / 2, 0.1], [N[b][0], N[b][1] + 0.5, 0]], at, "steel", r=0.05, **k) for a, b in [("/", "home"), ("/", "etc"), ("home", "asha"), ("asha", "notes")]],
            *[B(n, x, y, at, (2.9, 1.0, 0.6), "amber" if n == "/" else "steel", mono=True, hot=[hot[n]] if n in hot else [], **k) for n, (x, y) in N.items()]]
Q = lambda n: [N[n][0] + (2.1 if n != "/" else 2.2), N[n][1] - 0.1, 0.9]

L = reel(1, "Same command, different answer?", "Every program stands in one folder. pwd shows which one. That is why ls gives different answers.", "Same command, different answer. Why?")
L.scene("a", "Why two answers?", dict(type="stage", acc="amber", items=[lap([cmd("ls", "0"), out("notes.txt photo.jpg", "0.1", "#4fd6a8"), cmd("ls", "0.2"), out("hosts passwd ssh", "0.3", "#f2b24a")], y=0.0, s=1.04, fs=66), T("what changed?", 0, -2.8, "0.3", 0.8, "red")]),
  "I type L S, and |I see my files. A moment later, |the same command again, and |I see completely different files. Who changed them?")
L.scene("b", "You moved", dict(type="stage", acc="blue", items=[*tree(hot={"asha": "0.1", "etc": "0.2"}), me(*Q("asha")[:2], to=[dict(at="0.2", pos=[2.4, 0.2, 0.9], len=34)]), T("pwd = where am I?", 0, -3.8, "0.3", 0.8, "green")]),
  "Nobody. I was standing in another place. First |in my home, and then |in E T C. Every command asks silently, where are you? If you don't know it either, type |P W D.")
END(L, "Lost? Three letters show you where you are.", "Lost?", "Type pwd")

L = reel(2, "cd in 30 seconds", "cd notes, cd .., cd -, cd: down, up, back and home.", "4 ways to walk through Linux")
L.scene("a", "How do you walk?", dict(type="stage", acc="green", items=[*tree(hot={"notes": "0.1", "asha": "0.2", "/": "0.3"}), me(*Q("asha")[:2], to=[dict(at="0.1", pos=Q("notes"), len=22), dict(at="0.2", pos=Q("asha"), len=22), dict(at="0.3", pos=Q("/"), len=26), dict(at="1.0", pos=Q("asha"), len=26), dict(at="1.1", pos=Q("/"), len=26)]),
    *[G(t, 0, -3.9, a, "green", s=1.5, mono=True, until=u) for t, a, u in [("cd notes", "0.1", "0.2"), ("cd ..", "0.2", "0.3"), ("cd /", "0.3", "1.0"), ("cd", "1.0", "1.1")]], G("cd -", 0, -3.9, "1.1", "amber", s=1.5, mono=True)]),
  "How do you walk through Linux? |C D, and a name. You go down into the folder. |C D, two dots. One floor up. |C D, slash. To the very top.",
  "|Only C D, and nothing else. You're at home, from anywhere. |And C D minus is the back button. It brings you to the last place.")
END(L, "Down, up, home, and back. You don't need more.", "cd = home", "cd - = back")

L = reel(3, "One empty answer deleted everything", "January 2015: a Steam script on Linux could not find its own folder, and deleted from the root.", "One failed step deleted all their files")
L.scene("a", "How could it happen?", dict(type="stage", acc="red", items=[T("Steam on Linux, January 2015", 0, 4.6, "0", 0.52, "soft"), B("1  find my folder", 0, 3.2, "0.1", (7.8, 1.4, 0.8), "steel", hot=["0.1"]), B("2  delete all in it", 0, 1.4, "0.2", (7.8, 1.4, 0.8), "red", hot=["0.2", "1.1"]), B("(nothing)", 0, -0.8, "1.0", (5.0, 1.3, 0.8), "red", hot=["1.0"]), B("/", 0, -2.8, "1.1", (3.4, 1.6, 0.9), "red", h=1.2, hot=["1.1"])]),
  "A game program had a small script with two steps. |Step one, find your own folder. |Step two, delete everything in it. That's fine, isn't it?",
  "|One day, step one failed. The answer was empty. And step two? |It deleted from the root of the whole tree. People lost their own files, even on connected disks.")
END(L, "Before you delete, check where you are. And check that the last step worked.", "First pwd,", "then delete")

L = reel(4, "Works by day, fails at night", "A backup script with a relative path fails when a timer starts it from another folder. Use the full path.", "The backup worked by day. At night, nothing")
L.scene("a", "Why does it fail at night?", dict(type="stage", acc="violet", items=[B("by day", 0, 3.6, "0", (7.6, 1.3, 0.8), "blue", sub="started in  /home/asha/shop", hot=["0.1"]), T("found", 0, 2.2, "0.1", 0.8, "green"), B("at night", 0, 0.4, "0.2", (7.6, 1.3, 0.8), "violet", sub="started in  /home/asha", hot=["0.2"]), T("not found", 0, -1.0, "0.3", 0.8, "red"),
    B("data/orders.db", 0, -2.8, "0", (7.6, 1.2, 0.8), "steel", mono=True, until="1.1"), B("/home/asha/shop/data/orders.db", 0, -2.8, "1.1", (8.6, 1.2, 0.8), "green", mono=True, h=0.42, hot=["1.1"])]),
  "A backup script copies the file, data, orders. By day, you start it yourself, and |it works. At night, |the timer starts it, and the same script says, |file not found. Why?",
  "Because it was started from another place. From there, this short path leads to nowhere. |Write the full address, from the first slash on.")
END(L, "In scripts, always write the full path.", "In scripts:", "the full path")

L = reel(5, "Why is cd not a program?", "ls is a program. cd is a part of the shell, because nobody else can walk for you.", "ls is a program. cd is not. Why?")
L.scene("a", "Why not a program?", dict(type="stage", acc="green", items=[B("your shell", 0, 3.4, "0", (6.2, 1.5, 0.9), "blue", hot=["1.0"]), G("/home/asha", 0, 1.9, "0", "amber", s=1.0, mono=True, until="1.0"), P([[0, 1.3, 0], [1.2, 0.5, 0.3], [0, -0.3, 0]], "0.1", "amber", until="1.0"), B("a copy", 0, -1.1, "0.1", (6.2, 1.5, 0.9), "steel", until="1.0"), G("/etc", 0, -2.6, "0.2", "green", s=1.0, mono=True, until="1.0"), T("walks, ends, forgotten", 0, -3.9, "0.3", 0.65, "red", until="1.0"),
    G("/etc", 0, 1.7, "1.0", "green", s=1.4, mono=True), B("cd is a shell builtin", 0, -0.8, "1.1", (8.2, 1.4, 0.8), "green", mono=True, hot=["1.1"])]),
  "When you start a program, the shell |makes a copy of itself. If C D were a program, |the copy would walk into the new folder, and |then it ends. And you? You'd still stand where you were.",
  "|So the shell has to walk itself. C D is a part of the shell. Ask Linux with, type C D, and it says, |builtin.")
END(L, "Nobody else can walk for you. Not in life, and not in Linux.", "Nobody else can", "walk for you")

L = reel(6, "Two dots that open a door", "../ in a web address tries to leave the folder of the website. A good server works out the real path first.", "Two dots can open a closed door")
L.scene("a", "How does a server stop this?", dict(type="stage", acc="green", items=[B("/var/www/site", 0, 3.4, "0", (7.4, 1.5, 0.8), "green", mono=True, sub="for everybody", hot=["0"]), dict(k="block", t="", pos=[0, 0.7, 0], size=[8.4, 0.24, 2.2], color="amber", glass=True, at="0"), B("/etc", 0, -1.0, "0", (7.4, 1.5, 0.8), "red", mono=True, sub="only for the system"), G("../../..", 0, 1.8, "0.1", "red", s=1.2, mono=True), T("what is the real address?", 0, -2.8, "1.0", 0.66, "amber"), T("outside: refused", 0, -4.0, "1.1", 0.85, "green")]),
  "A web server shows one folder to the world. The rest is private. Now somebody writes |two dots into the address, again and again. One up, one up. He wants to walk out of the folder.",
  "A good server doesn't just open it. |First, it works out where the path really ends. Outside of my folder? |Refused. This check is needed in every program that opens files for strangers.")
END(L, "Never trust a path from a stranger. Work out the real place first.", "Real path first,", "then decide")
