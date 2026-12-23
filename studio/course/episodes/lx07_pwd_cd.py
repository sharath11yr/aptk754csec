"""Linux 07 - pwd and cd: the place where the shell stands, and why every command depends on it."""
from lesson import Lesson
L = Lesson(__file__, "lx07", "pwd and cd", dict(
  title="pwd and cd: How the Shell Knows Where You Are | Linux for Cyber Security 07",
  playlist="Linux for Cyber Security",
  description="""The same command, typed twice, gives two different answers. Why? Because every program in Linux stands somewhere, and it never tells you. In this lesson you see where this place is stored, how you move, and how one failed step deleted people's files.

In this lesson:
- The working directory: every program has one
- pwd, cd, and the short ways: ~ and - and .. and .
- Absolute and relative paths, with one street example
- Why cd is not a program like ls
- Real applications: the job that works by day and fails at night, the Steam bug of January 2015, and how a web server stops ../
- Four common doubts, and three practice questions

Commands in this lesson: pwd, cd, cd .., cd -, cd ~

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHERE", "AM I?"], items=[dict(k="person", pos=[-5.2, -0.9, 0], color="blue", at="0", s=1.6), dict(k="block", t="/home/asha", pos=[2.8, 0.4, 0], size=[8.2, 1.7, 0.9], color="amber", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="$ pwd", pos=[2.8, -2.0, 0], size=[8.2, 1.7, 0.9], color="green", at="0", mono=True)]),
  tags=["linux", "pwd command", "cd command", "linux commands", "relative path", "absolute path", "working directory", "linux for beginners", "learn linux", "cyber security course"]))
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

me = lambda x, y, at="0", to=None, **k: dict(k="person", pos=[x, y, 0.9], at=at, color="blue", s=k.pop("s", 0.62), **({"to": to} if to else {}), **k)
N = {"/": (0, 3.4), "home": (-3.8, 1.5), "etc": (3.8, 1.5), "asha": (-6.0, -0.5), "ravi": (-1.6, -0.5), "ssh": (3.8, -0.5), "notes": (-6.0, -2.4)}
E = [("/", "home"), ("/", "etc"), ("home", "asha"), ("home", "ravi"), ("etc", "ssh"), ("asha", "notes")]
def tree(at="0", hot={}, skip=()):  # the map of the last lesson, with room for a person next to every folder
    return [*[W([[N[a][0], N[a][1] - 0.4, 0], [(N[a][0] + N[b][0]) / 2, (N[a][1] + N[b][1]) / 2, 0.1], [N[b][0], N[b][1] + 0.4, 0]], at, "steel", r=0.04) for a, b in E if b not in skip],
            *[B(n, x, y, at, (2.5, 0.8, 0.5), "amber" if n == "/" else "steel", mono=True, hot=[hot[n]] if n in hot else []) for n, (x, y) in N.items() if n not in skip]]
P_ = lambda n: [N[n][0] + 1.75, N[n][1] - 0.1, 0.9]
L.scene("hook", "", dict(type="stage", acc="amber", items=[
    lap([cmd("ls", "0", p="$"), line("notes.txt  photo.jpg", "0.1", color="green"), line("", "0.2"), cmd("ls", "0.2", p="$"), line("hosts  passwd  ssh", "0.3", color="amber")], x=-2.8, s=1.22, fs=60), T("same command", 6.2, 2.4, "0.2", 0.65), T("another answer", 6.2, 1.0, "0.3", 0.65, "amber"), T("why?", 6.2, -0.8, "1.1", 1.0, "red")]),
  "I type L S. |I see my notes, and a photo. A minute later I type |exactly the same two letters. And now I get |something completely different. Nobody has touched the files.",
  "So what has changed? Not the command. |I have. I was standing in another place. Every command in Linux secretly asks, where are you? Today you'll see where this answer is stored.")
L.scene("title", "", dict(type="title", text="pwd and cd", n=7, at="0.1"),
  "Lesson seven. |P W D, and C D.")
L.scene("map", "You always stand somewhere", dict(type="stage", acc="blue", items=[*tree(hot={"asha": "0.1"}), me(*P_("asha")[:2], at="0.1"), T("you are here", -2.9, -1.75, "0.2", 0.5, "blue", until="1.0"),
    B("$ pwd", 4.4, -2.0, "1.1", (6.6, 1.0, 0.7), "steel", mono=True, hot=["1.1"]), T("/home/asha", 4.4, -3.05, "1.2", 0.62, "green", mono=True)]),
  "Do you remember the tree from the last lesson? A shell always stands |on one point of this tree. |You are here, like the red point on the map at a railway station. This place is called the working directory.",
  ("How do you ask for it? |P W D. Three letters for, print working directory. |Slash home, slash asha. That's my place. If you ever feel lost, this is the first command.", "")) 
L.scene("where", "Where is this place stored?", dict(type="stage", acc="amber", items=[
    B("kernel", 0, 3.2, "0", (13.0, 1.1, 0.8), "amber"), *[B(t, x, 0.9, "0.1", (4.6, 1.5, 0.9), c, sub=u, d=i * 8, mono=True, hot=[h]) for i, (t, x, c, u, h) in enumerate([("bash", -5.4, "blue", "window 1", "0.2"), ("bash", 0, "blue", "window 2", "0.3"), ("nginx", 5.4, "green", "web server", "0.4")])],
    *[G(t, x, -0.7, a, "amber", s=0.85, mono=True) for t, x, a in [("/home/asha", -5.4, "0.2"), ("/etc", 0, "0.3"), ("/", 5.4, "0.4")]], T("/proc/<number>/cwd", 0, -2.2, "1.1", 0.7, "green", mono=True)]),
  "And who remembers it? The kernel. For |every running program, the kernel keeps one small note. This window stands in |home, asha. The second window stands |in E T C. And the web server has |its own place too. So two windows can stand in two places, and nobody disturbs the other.",
  "You can even see this note. In |proc, the window into the kernel, every program has an entry called C W D. Current working directory.")
L.scene("cd", "cd: take a step", dict(type="stage", acc="green", items=[*tree(hot={"notes": "0.2", "/": "1.1", "asha": "1.2"}),
    me(*P_("asha")[:2], to=[dict(at="0.2", pos=P_("notes"), len=26), dict(at="0.3", pos=P_("asha"), len=26), dict(at="1.1", pos=P_("/"), len=34), dict(at="1.2", pos=P_("asha"), len=34)]),
    *[G(t, 4.6, -2.3, a, "green", s=1.15, mono=True, until=u) for t, a, u in [("cd notes", "0.1", "0.3"), ("cd ..", "0.3", "1.0"), ("cd /", "1.1", "1.2"), ("cd", "1.2", None)]]]),
  "Now we walk. C D means, change directory. |C D notes. I go |down into my notes. And back? |Two dots. They always mean, one floor up, to the parent.",
  ("|C D, slash, brings me to the very beginning of the tree. And if I only type |C D, and nothing else, I'm at home again. From anywhere. You can't get lost.", "cd .. = one up.   cd = home."))
L.scene("rel", "Two ways to say where", dict(type="stage", acc="violet", items=[*tree(hot={"ssh": "0.2"}), me(*P_("asha")[:2]),
    W([[0.9, 3.6, 0.6], [5.6, 3.0, 0.8], [5.4, 1.4, 0.8], [5.3, -0.3, 0.6]], "0.1", "green", r=0.08, until="1.0", len=36), B("/etc/ssh", 5.4, -2.2, "0.2", (5.6, 1.2, 0.8), "green", mono=True, sub="absolute: starts at /", until="1.0", hot=["0.2"]),
    W([[-6.0, -0.9, 0.8], [-4.0, -1.5, 0.9], [-1.0, -1.5, 0.9], [-1.6, -0.9, 0.8]], "1.1", "violet", r=0.08, len=30), B("../ravi", 5.4, -2.2, "1.1", (5.6, 1.2, 0.8), "violet", mono=True, sub="relative: starts here", hot=["1.1"])]),
  "There are two ways to tell somebody a place. The first is the full address. City, street, number. |It begins at the root, with a slash. |E T C, S S H. It's right from everywhere, no matter where you stand. This is called an absolute path.",
  ("The second way is, go one house back, and then the next door. |Two dots, slash, ravi. It's short, but it's only right from where I'm standing. From another street, you arrive in a wrong house. This is a relative path.", "Starts with / = absolute.   Without / = from here"))
L.scene("built", "Why cd is not a program", dict(type="stage", acc="green", items=[
    B("your shell", -5.2, 2.2, "0", (4.8, 1.6, 0.9), "blue", hot=["0.1"]), G("/home/asha", -5.2, 0.7, "0", "amber", s=0.9, mono=True, until="1.2"), W([[-2.7, 2.2, 0], [0, 2.7, 0.2], [2.5, 2.2, 0]], "0.2", "amber", until="1.0"), B("copy", 5.0, 2.2, "0.2", (4.8, 1.6, 0.9), "steel", sub="a new program", until="1.0"), G("/etc", 5.0, 0.7, "0.3", "green", s=0.9, mono=True, until="1.0"), T("ends, and its place is forgotten", 5.0, -0.7, "0.4", 0.48, "red", until="1.0"),
    B("chdir", 4.6, 2.2, "1.1", (4.8, 1.6, 0.9), "amber", mono=True, sub="the shell asks the kernel", hot=["1.1"]), W([[-2.7, 2.2, 0], [0, 2.7, 0.2], [2.1, 2.2, 0]], "1.1", "green"), G("/etc", -5.2, 0.6, "1.2", "green", s=1.1, mono=True), B("$ type cd", 2.4, -0.6, "1.3", (8.0, 1.1, 0.8), "steel", mono=True), T("cd is a shell builtin", 2.4, -1.9, "1.3", 0.62, "green", mono=True, d=12)]),
  "Now something that many people never notice. L S is a program, a file in U S R, bin. For it, |the shell makes a copy of itself, you know it from lesson two. |The copy has its own place. If C D worked like this, |the copy would walk away, and then it ends. |And your shell? Still standing where it was.",
  ("So C D can't be a program. |The shell does it itself. It asks the kernel, move me. |And now the shell stands in the new place. You can prove it. |Type C D, and Linux says, it's a built in part of the shell.", "Nobody else can walk for you"))
L.scene("short", "Short ways", dict(type="stage", acc="blue", items=[
    *[B(t, -6.0 + i * 4.0, 1.7, a, (3.5, 1.9, 0.9), c, mono=True, sub=u, hot=[a], h=1.0) for i, (t, u, a, c) in enumerate([("~", "my home", "0.1", "blue"), ("-", "the last place", "0.2", "amber"), ("..", "one up", "0.3", "violet"), (".", "here", "0.4", "green")])], T("cd -   like the back button", 0, -0.6, "0.2", 0.6, "amber", mono=False), T("Tab: Linux finishes the name for you", 0, -2.0, "1.1", 0.7, "green")]),
  "Four small signs save you a lot of typing. |The wave is my home. |Minus is the last place. C D, minus, is like the back button of your browser. |Two dots, one up. And |one dot is, here.",
  "And the best helper is a key. Type the first letters of a folder, and |press tab. Linux writes the rest. And if it doesn't, then the name isn't there, or there are several. So it also protects you from typing errors.")

L.scene("app1", "Real application 1: works by day, fails at night", dict(type="stage", acc="violet", items=[
    B("you, by day", -4.8, 3.0, "0", (6.0, 1.1, 0.8), "blue", sub=None), G("/home/asha/shop", -4.8, 1.8, "0.1", "amber", s=0.85, mono=True), B("backup.sh", -4.8, 0.3, "0.1", (6.0, 1.2, 0.8), "green", mono=True, sub="copy  data/orders.db"), T("found", -4.8, -1.0, "0.1", 0.75, "green", d=12),
    B("timer, at 2 in the night", 4.8, 3.0, "0.2", (7.0, 1.1, 0.8), "violet"), G("/home/asha", 4.8, 1.8, "0.3", "amber", s=0.85, mono=True), B("backup.sh", 4.8, 0.3, "0.3", (6.0, 1.2, 0.8), "steel", mono=True, sub="copy  data/orders.db"), T("not found!", 4.8, -1.0, "0.3", 0.75, "red", d=12), T("/home/asha/shop/data/orders.db", 0, -2.3, "1.1", 0.66, "green", mono=True)]),
  "Is this only theory? Application one. An engineer writes a small backup script. By day, |she tests it, and it works. Then a timer should start it |every night at two. In the morning, there's no backup. The script is the same. But the timer |starts it from another place, and from there, data, orders, doesn't exist.",
  ("This is one of the most common faults on servers. The repair is one line. |Write the full address, from the root. Then it doesn't matter who starts it, or from where.", "In scripts: always the full path"))
L.scene("app2", "Real application 2: a step that failed", dict(type="stage", acc="red", items=[
    B("1  find my own folder", -4.6, 2.9, "0.1", (7.6, 1.2, 0.8), "steel", hot=["0.1"]), B("2  delete everything in it", -4.6, 1.1, "0.2", (7.6, 1.2, 0.8), "red", hot=["0.2", "1.2"]), T("January 2015", 5.0, 3.6, "0", 0.6, "soft"), B("Steam folder", 5.0, 1.9, "0.1", (5.6, 1.3, 0.8), "blue", until="1.1"),
    B("(nothing)", 5.0, 1.9, "1.1", (5.6, 1.3, 0.8), "red", hot=["1.1"]), B("/", 5.0, 0.0, "1.2", (3.2, 1.3, 0.8), "red", h=1.0, hot=["1.2"]), T("cd worked? only then go on", 0, -2.0, "1.3", 0.75, "green")]),
  "Application two, a famous one. In January twenty fifteen, people used Steam, the game shop, on Linux. A script in it did two things. |First, find the folder where Steam lives. |Second, delete everything in this folder. That was fine, as long as step one worked.",
  ("But some people had moved the folder. Step one failed, and |the answer was empty. And step two? Delete everything in, nothing, slash. |In the root. People lost their own files, even on connected disks. So the rule is, |check that the step worked, before you do something dangerous.", "First pwd, then rm"))
L.scene("app3", "Real application 3: the web server and the two dots", dict(type="stage", acc="green", items=[
    B("/var/www/site", -4.4, 2.6, "0.1", (6.2, 1.3, 0.8), "green", mono=True, sub="for everybody"), dict(k="block", t="", pos=[0.2, 1.4, 0], size=[0.28, 4.4, 2.2], color="amber", glass=True, at="0.1"), B("/etc", 4.8, 2.6, "0.2", (4.6, 1.3, 0.8), "red", mono=True, sub="only for the system"),
    G("../../..", -4.4, 0.6, "0.2", "red", s=1.1, mono=True, to=[dict(at="0.3", pos=[-1.8, 0.6, 1.0], len=24)]), T("wanted: out of the folder", -4.4, -0.7, "0.3", 0.52, "red"), T("1  work out the real address", 0, -1.5, "1.1", 0.62, "green"), T("2  still inside?  if not: refuse", 0, -2.45, "1.2", 0.62, "green")]),
  "Application three. A web server shows files from |one folder to the whole world. All the rest of the disk is private. Now somebody asks for a page, and writes |two dots into the address. One up, one up, one up. He wants to |walk out of the folder.",
  ("A good web server doesn't believe the address. |First it works out where the path really ends. |Then it checks, is this still inside my folder? If not, refused. In October twenty twenty one, one version of the Apache web server made a mistake exactly here, and everybody had to update quickly.", "Work out the real path first, then decide"))

L.doubts(
  ("cd says: no such file or directory", [lap([cmd("cd Notes", "0", p="$"), line("No such file or directory", "0", d=16, color="red"), cmd("ls", "0.1", p="$"), line("notes  photos", "0.1", d=12, color="green", hl="0.2")], x=-3.0, s=1.2, fs=60), T("Notes", 6.2, 2.0, "0.2", 0.8, "red", mono=True), T("notes", 6.2, 0.6, "0.2", 0.8, "green", mono=True)], "red",
    ("C D says, no such file or directory. But I know that it exists! |Look with L S. What's really there? |Notes with a small n. For Linux, big and small letters are different names. And use tab, then this can't happen.", "")),
  ("Folder names with a space?", [B("cd my photos", -4.6, 2.4, "0", (6.4, 1.3, 0.8), "red", mono=True, hot=["0.1"]), T("two words", -4.6, 1.1, "0.1", 0.6, "red"), B('cd "my photos"', 4.6, 2.4, "0.2", (6.8, 1.3, 0.8), "green", mono=True, hot=["0.2"]), T("one name", 4.6, 1.1, "0.2", 0.6, "green"), T("my_photos", 0, -0.8, "0.3", 0.8, "amber", mono=True)], "amber",
    ("My folder has a space in its name, and C D doesn't work. Why? Because |the shell cuts at the space, and sees two words. |Put it in quotation marks, and it's one name. Even better, |never use spaces in names. Use a line instead.", "")),
  ("Can I go higher than /?", [B("/", 0, 1.8, "0", (3.6, 2.2, 1.0), "amber", h=1.5, hot=["0.1"]), W([[1.9, 2.2, 0], [4.2, 3.6, 0.3], [4.2, 0.4, 0.3], [1.9, 1.4, 0]], "0.1", "violet", r=0.08, len=30), T("cd ..", 5.8, 2.0, "0.1", 0.7, "violet", mono=True), T("the root is its own parent", 0, -0.4, "0.2", 0.65, "green")], "violet",
    ("What happens if I stand on the root, and go one up? |Nothing. You stay where you are. |The root is its own parent. So you can't fall out of the tree.", "")),
  ("Why does every window start at home?", [B("login", -5.4, 1.8, "0", (3.8, 1.4, 0.8), "steel"), W([[-3.4, 1.8, 0], [-2.4, 1.8, 0.1], [-1.4, 1.8, 0]], "0.1", "amber"), B("your home", 1.0, 1.8, "0.1", (4.4, 1.4, 0.8), "blue", hot=["0.1"]), T("written in /etc/passwd", 1.0, 0.4, "0.1", 0.55, "soft"), me(5.0, 1.6, "0.1", s=0.9), T("the copy starts where its mother stands", 0, -1.6, "0.2", 0.6, "green")], "blue",
    ("Why does a new window start in my home? |At the login, Linux reads your home from a list of users, and puts your shell there. |And every program that you start from a shell begins at the place where the shell is standing.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    *[dict(i, until="1.0") for i in tree(skip=("notes",))], me(*P_("asha")[:2], until="1.0", to=[dict(at="0.1", pos=P_("home"), len=24), dict(at="0.1", d=28, pos=P_("/"), len=24)]), G("cd ../..", 3.0, -2.2, "0", "violet", s=1.3, mono=True, until="1.0"),
    *[B(t, 0, 2.8 - i * 1.7, "1", (9.0, 1.2, 0.8), c, mono=True, until="2.0", hot=[h] if h else []) for i, (t, c, h) in enumerate([("../music", "steel", None), ("/home/asha/music", "green", "1.1"), ("music", "steel", None)])], T("starts with /", 6.7, 1.1, "1.1", 0.55, "green", until="2.0"),
    lap([cmd("cd /etc", "2", p="$"), cmd("cd /var/log", "2", d=20, p="$"), cmd("cd -", "2", d=44, p="$"), line("/etc", "2.1", color="green", hl="2.1")], at="2", x=0, s=1.2, fs=64)]),
  "Your turn. Question one. You're in home, asha, and you type C D, two dots, slash, two dots. Where are you? |One up is home, and one more, the root.",
  "Question two. Which of these three is right from every place? |The one that starts with a slash.",
  "Question three. First E T C, then var log, and then C D minus. Where do you stand now? |In E T C again, the last place before.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="pwd", color="green", at="0.1", lines=["where am I?"]), dict(big="cd", color="blue", at="0.2", lines=["walk. alone:", "back home"]), dict(big="/...", color="amber", at="0.3", lines=["full address,", "right everywhere"]), dict(big="../...", color="violet", at="0.4", lines=["from here,", "short, but only", "right here"])]),
  "Let us put it together. |P W D asks, where am I? |C D walks, and alone it brings you home. |A path with a slash at the beginning is right everywhere. |A path without it is only right from here.",
  "Now open your machine. Walk to the root, look around, and come home with two letters.")
L.scene("end", "", dict(type="end", next="ls: how Linux lists a folder"),
  "You can walk now. But when you arrive in a folder, what do you really see? L S shows you names. But it hides some of them, and behind every name, there's much more. That's the next video. See you there.")
L.save()
