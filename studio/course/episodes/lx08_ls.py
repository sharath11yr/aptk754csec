"""Linux 08 - ls: a folder is only a list, and ls reads it in one or two questions."""
from lesson import Lesson
L = Lesson(__file__, "lx08", "ls", dict(
  title="ls: How Linux Lists a Folder, and What It Hides | Linux for Cyber Security 08",
  playlist="Linux for Cyber Security",
  description="""The folder looks empty, but it is not. ls shows you names, and it keeps some of them quiet. In this lesson you see what a folder really is, what ls asks the kernel, and how to read every part of the long list.

In this lesson:
- A folder is a list: names, and a number for every name
- What happens inside when you type ls
- ls -l: the identity card of a file, part by part
- ls -a: hidden files, and the small shortcut that created them
- ls -h and ls -t: readable sizes, and the newest first
- Real applications: the photos your gallery does not show, the .git folder on a website, and a defender who looks in /tmp
- Four common doubts, and three practice questions

Commands in this lesson: ls, ls -l, ls -a, ls -lh, ls -lt

Look only into systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["IS IT REALLY", "EMPTY?"], items=[dict(k="block", t="$ ls", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="steel", at="0", mono=True), dict(k="block", t=".secret", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "ls command", "ls -la", "hidden files linux", "linux commands", "linux for beginners", "file permissions", "learn linux", "cyber security course"]))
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

CARD = [("-", "kind", "amber"), ("rw-r--r--", "who may", "violet"), ("1", "names", "steel"), ("asha", "owner", "blue"), ("asha", "group", "blue"), ("1572864", "size", "green"), ("Dec 23 21:53", "changed", "amber"), ("film.mp4", "name", "green")]
L.scene("hook", "", dict(type="stage", acc="red", items=[
    lap([cmd("ls", "0.1", p="$"), line("", "0.2"), cmd("ls -a", "1.1", p="$"), line(".  ..  .secret", "1.2", color="red", hl="1.2")], x=-2.8, s=1.22, fs=64), T("nothing here?", 6.2, 2.0, "0.2", 0.7, "soft"), T("look again", 6.2, 0.4, "1.1", 0.75, "red")]),
  "You open a folder on Linux. |You type L S. And |nothing comes back. Empty. So you could delete it, right?",
  "Wait. Type the same thing again, but |with minus a. And suddenly |there's a file. It was there the whole time. Why did Linux not tell you? And who decided that?")
L.scene("title", "", dict(type="title", text="ls", n=8, at="0.1"),
  "Lesson eight. |L S. It means, list.")
L.scene("folder", "What is a folder, really?", dict(type="stage", acc="amber", items=[
    B("a box?", -5.4, 2.4, "0.1", (4.4, 2.2, 1.6), "steel", until="1.0"), T("no", -5.4, 0.6, "0.2", 0.8, "red", until="1.0"),
    B("folder  shop", 2.6, 3.3, "0.3", (8.6, 1.0, 0.8), "amber"), *[B(n, 0.9, 1.9 - i * 1.25, "0.3", (5.2, 1.0, 0.7), "blue", mono=True, d=8 + i * 6) for i, n in enumerate(["notes.txt", "film.mp4", "photos"])], *[B(n, 5.4, 1.9 - i * 1.25, "1.1", (2.9, 1.0, 0.7), "green", mono=True, d=i * 6) for i, n in enumerate(["1155", "1160", "1172"])],
    B("the disk", -5.4, 1.4, "1.2", (4.4, 3.4, 1.2), "steel"), W([[-3.1, 1.4, 0.3], [-2.4, 1.6, 0.4], [-1.8, 1.9, 0.3]], "1.2", "green")]),
  "First, what is a folder? We think of |a box, with files inside. |That's not true. A folder is |a list. Like the list of names at the door of a big apartment house.",
  ("In every line there's a name, and |a number. The number tells Linux where to find everything else about this file. |The file itself lies somewhere on the disk, not in the folder. Keep this picture. Half of Linux gets easy with it.", "A folder = a list of names and numbers"))
L.scene("inside", "What happens when you type ls", dict(type="stage", acc="green", items=[
    B("ls", -6.0, 2.6, "0.1", (3.4, 1.5, 0.9), "blue", mono=True, hot=["0.1", "1.1"]), B("kernel", 0, 2.6, "0.2", (3.8, 1.5, 0.9), "amber", hot=["0.2"]), B("the list", 6.0, 2.6, "0.3", (3.8, 1.5, 0.9), "steel", hot=["0.3"]),
    W([[-4.2, 2.8, 0], [-3.0, 3.1, 0.1], [-2.0, 2.8, 0]], "0.2", "blue"), W([[2.0, 2.8, 0], [3.0, 3.1, 0.1], [4.0, 2.8, 0]], "0.3", "blue"), W([[4.0, 2.2, 0], [0, 1.3, 0.3], [-4.2, 2.2, 0]], "0.4", "green"),
    *[G(n, -5.2 + i * 5.2, -0.4, "0.4", "steel", s=1.0, mono=True, d=i * 5, until="1.1") for i, n in enumerate(["notes.txt", "film.mp4", "photos"])], *[G(n, -5.2 + i * 5.2, -0.4, "1.1", "green", s=1.0, mono=True, d=i * 5) for i, n in enumerate(["film.mp4", "notes.txt", "photos"])], T("sorted by name", 0, -1.7, "1.1", 0.6, "green")]),
  "Now we look inside. You press enter, and |L S starts. It's a small program. It asks |the kernel, please open this folder. The kernel |reads the list, and |gives the names back.",
  "In the list, the names have no nice order. So L S |sorts them, A to Z, and writes them on your screen in columns. That's all. It never opened one of your files. It only read the list.")
L.scene("long", "ls -l: the second question", dict(type="stage", acc="violet", items=[
    lap([cmd("ls -l", "0.1", p="$"), line("-rw-r--r--  1572864  film.mp4", "0.3", color="green"), line("-rw-r--r--        3  notes.txt", "0.3", d=8, color="green"), line("drwxr-xr-x     4096  photos", "0.3", d=16, color="blue")], x=-3.0, s=1.2, fs=50),
    *[B(t, 6.2, 2.8 - i * 1.5, "0.2", (4.4, 1.1, 0.7), "violet", d=i * 10, mono=True, hot=[]) for i, t in enumerate(["1160 ?", "1155 ?", "1172 ?"])], T("one question for every name", 5.2, -1.9, "1.1", 0.45, "amber")]),
  "Names are nice, but how big is it? Who owns it? |Add minus L. L for long. Now L S asks a second question. |For every name it goes to the kernel again, and says, show me the card of this number. |And you get one line for each file.",
  "That's why L S minus L can feel slow in a folder with a million files. |It's not one question. It's a million questions.")
L.scene("card", "Read one line, part by part", dict(type="stage", acc="amber", items=[
    B("-rw-r--r-- 1 asha asha 1572864 Dec 23 21:53 film.mp4", 0, 3.2, "0", (16.4, 1.1, 0.8), "steel", mono=True, h=0.46),
    *[B(t, x, y, a, (w, 1.2, 0.8), c, mono=True, sub=u, hot=[a]) for t, u, x, y, w, c, a in [("-", "what kind", -6.4, 1.2, 3.4, "amber", "0.1"), ("rw-r--r--", "who may do what", -1.6, 1.2, 5.0, "violet", "0.2"), ("1", "how many names", 4.4, 1.2, 4.6, "steel", "0.3"),
      ("asha  asha", "owner and group", -5.6, -0.6, 5.0, "blue", "1.1"), ("1572864", "size in bytes", 0, -0.6, 4.8, "green", "1.2"), ("Dec 23 21:53", "last change", 5.5, -0.6, 5.0, "amber", "1.3")]]]),
  "Let us read one line together, from left to right. The first sign says, |what kind of thing is it? The next nine say, |who may read, write and start it. They get their own lesson. The number after that is, |how many names this file has.",
  ("Then |the owner, and the group. Then |the size, in bytes. And |the time of the last change. At the end, the name. Not so scary any more, is it?", "Kind, rights, owner, size, time, name"))
L.scene("kind", "The first sign", dict(type="stage", acc="blue", items=[
    *[B(t, -5.6 + i * 5.6, 2.0, a, (4.6, 2.4, 1.0), c, mono=True, h=1.2, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("-", "a normal file", "0.1", "green"), ("d", "a folder", "0.2", "blue"), ("l", "a link", "0.3", "violet")])], T("tools -> /usr/bin", 0, -0.6, "0.4", 0.75, "violet", mono=True), T("the arrow shows where it leads", 0, -1.8, "0.4", 0.5, "soft", d=10)]),
  ("You'll see three signs all the time. |A minus is a normal file. |D is a directory, a folder. And |L is a link, a sign that points to another place. L S even |shows you with an arrow, where it leads.", "- file,  d folder,  l link"))
L.scene("hidden", "Why are some files hidden?", dict(type="stage", acc="red", items=[
    *[B(t, -5.4, 2.8 - i * 1.4, a, (5.0, 1.1, 0.8), c, mono=True, hot=[a] if a != "0" else []) for i, (t, c, a) in enumerate([(".", "amber", "0.1"), ("..", "amber", "0.2"), (".secret", "red", "1.2"), ("notes.txt", "green", "0")])],
    B("starts with a dot?", 1.4, 1.4, "0.3", (6.2, 1.4, 0.8), "violet", hot=["0.3", "1.1"]), W([[-2.8, 1.4, 0], [-2.2, 1.5, 0.1], [-1.8, 1.4, 0]], "0.3", "violet"), T("then skip it", 1.4, 0.0, "0.3", 0.6, "violet", d=14), T("meant: only these two", 1.4, 3.2, "1.0", 0.5, "amber"), T("hidden by accident", 5.0, -1.9, "1.2", 0.6, "red")]),
  "And now the secret of the empty folder. Every folder has two special entries. |One dot, that's the folder itself. |Two dots, that's its parent. In the early days of Unix, somebody didn't want to see them in every list. So L S got a small test. |If the name starts with a dot, skip it.",
  ("Do you see the mistake? The test should skip only these two. But it |skips every name with a dot in front. |Suddenly, files could be hidden. Rob Pike, one of the people of early Unix, told this story. A small shortcut, and today the whole world lives with it.", "Hidden = the name starts with a dot"))
L.scene("opts", "Letters you can combine", dict(type="stage", acc="green", items=[
    *[B(t, -6.0 + i * 4.0, 2.4, a, (3.5, 2.0, 0.9), c, mono=True, h=0.95, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("-a", "all", "0.1", "red"), ("-l", "long", "0.2", "violet"), ("-h", "human", "0.3", "green"), ("-t", "time, newest first", "0.4", "amber")])],
    T("1572864", -4.4, 0.1, "0.3", 0.7, "soft", mono=True), W([[-2.4, 0.1, 0.2], [-1.2, 0.2, 0.3], [0.0, 0.1, 0.2]], "0.3", "green", d=8), T("1.5M", 1.6, 0.1, "0.3", 0.9, "green", mono=True, d=14), B("$ ls -lah", 0, -1.8, "1.1", (7.4, 1.3, 0.9), "steel", mono=True, hot=["1.1"])]),
  "These small letters are called options. |A means all, also the hidden ones. |L means long. |H means human. One million, five hundred seventy two thousand bytes? No. One point five megabytes. And |T sorts by time, the newest first.",
  ("You can write them together. |L S, minus, L A H. All files, long, and readable for humans. People who work with Linux type this many times every day.", "ls -lah"))

L.scene("app1", "Real application 1: photos your gallery does not show", dict(type="stage", acc="blue", items=[
    B("folder: stickers", -5.0, 2.8, "0", (6.4, 1.2, 0.8), "blue"), *[B("", -7.0 + i * 2.0, 1.1, "0", (1.6, 1.4, 0.4), c, d=i * 5) for i, c in enumerate(["amber", "green", "violet"])], B(".nomedia", -5.0, -0.8, "0.2", (6.4, 1.2, 0.8), "red", mono=True, sub="an empty file", hot=["0.2"]),
    B("media scanner", 4.8, 2.8, "0.1", (6.4, 1.2, 0.8), "green", hot=["1.1"]), W([[1.5, 2.8, 0], [0, 3.0, 0.1], [-1.7, 2.8, 0]], "0.1", "green"), T("I go past this folder", 4.8, 1.2, "1.1", 0.55, "amber"), T("the pictures are still there", 4.8, -0.8, "1.2", 0.5, "green")]),
  "Where do you meet this in real life? Application one is in your pocket. An app stores hundreds of small pictures on an Android phone. |A part of Android scans the folders, and tells the gallery what it found. But you don't want stickers between your holiday photos. So the app puts one file there. |Dot, nomedia.",
  "The scanner sees this name, and |goes past the folder with everything in it. But be careful. The pictures are not locked. |They're only not shown. Every file manager that looks into the folder can find them.")
L.scene("app2", "Real application 2: the folder nobody saw", dict(type="stage", acc="red", items=[
    B("ls", -5.4, 3.2, "0", (5.4, 1.0, 0.8), "steel", mono=True), *[B(n, -5.4, 1.9 - i * 1.2, "0", (5.4, 0.95, 0.7), "green", mono=True, d=6 + i * 5) for i, n in enumerate(["index.html", "style.css"])], B(".git", -5.4, -0.6, "0.2", (5.4, 1.1, 0.8), "red", mono=True, hot=["0.2"]),
    W([[-2.6, 0.8, 0], [-0.4, 1.4, 0.3], [1.6, 1.4, 0]], "0.1", "amber"), B("public website", 5.0, 1.4, "0.1", (6.0, 1.5, 0.9), "blue"), T("every old version of the code", 4.6, -0.3, "0.3", 0.5, "red"), T("sometimes with keys", 4.6, -1.3, "0.3", 0.5, "red", d=14), T("the server refuses names with a dot", 1.0, -2.3, "1.1", 0.5, "green")]),
  "Application two. A programmer finishes a website, looks with L S, sees two files, and |copies the whole folder to the server. What did he not see? |Dot git. In this folder, a tool called git keeps |every old version of the code. Sometimes with passwords and keys in it.",
  ("Does this really happen? The company Truffle Security looked at one million popular websites, and found this folder open on about four thousand five hundred. The repair is easy. Look with minus a before you copy, and |tell the web server never to give out this folder.", "Before you publish: ls -a"))
L.scene("app3", "Real application 3: a defender looks around", dict(type="stage", acc="green", items=[
    lap([cmd("ls -lat /tmp", "0.1", p="$"), line("-rwxr-xr-x  www-data  .update", "0.3", color="red", hl="0.3"), line("-rw-r--r--  asha      list.txt", "0.2", color="soft")], x=-3.0, s=1.2, fs=50),
    *[T(t, 6.0, 2.8 - i * 1.3, a, 0.55, c) for i, (t, a, c) in enumerate([("hidden name", "1.1", "red"), ("may be started", "1.2", "amber"), ("owner: web server", "1.3", "blue")])], T("a question, not a proof", 5.8, -1.7, "1.4", 0.48, "green")]),
  "Application three. A security engineer checks a server of her company, with permission. |All files, long, the newest first, in the folder T M P. You know why T M P: |everybody may write there. And |one line at the top looks strange.",
  ("She reads only what you've learned today. |The name starts with a dot. |It may be started like a program. |And the owner is the web server, which shouldn't make programs at all. |That's not a proof. But it's a very good question, and now she looks deeper.", "One line can start an investigation"))

L.doubts(
  ("Is a hidden file protected?", [B(".secret", -4.6, 2.4, "0", (5.4, 1.5, 0.9), "red", mono=True), T("not shown", -4.6, 1.0, "0.1", 0.7, "amber"), dict(k="lock", pos=[4.6, 2.2, 0], s=1.1, at="0.2"), T("rights protect", 4.6, 0.2, "0.2", 0.7, "green")], "red",
    ("Is a hidden file safe from other people? No. |Hidden only means, not shown. Everybody can type minus a. |What really protects a file are the rights, these nine signs in the long list.", "")),
  ("My folder is full of films. Why 4096?", [B("photos", -4.8, 2.4, "0", (5.4, 1.4, 0.9), "blue", mono=True, sub="4096"), T("the size of the list", -4.8, 0.9, "0.1", 0.6, "amber"), B("$ du -sh photos", 4.4, 2.4, "0.2", (7.4, 1.4, 0.9), "steel", mono=True, hot=["0.2"]), T("everything inside", 4.4, 0.9, "0.2", 0.6, "green")], "amber",
    ("My folder is full of films. Why does the long list say only four thousand ninety six? Because |that's the size of the list, not of the films. |For everything inside, there's another command. D U, disk usage.", "")),
  ("Why are the names in colours?", [*[B(n, -5.6 + i * 5.6, 2.2, a, (4.8, 1.4, 0.8), c, mono=True, sub=u, hot=[a]) for i, (n, u, c, a) in enumerate([("photos", "folder", "blue", "0.1"), ("backup.sh", "can be started", "green", "0.2"), ("tools", "link", "violet", "0.3")])], T("only paint, to help your eyes", 0, 0.0, "0.4", 0.6, "soft")], "blue",
    ("Why are the names in different colours? They show the kind. On most systems, |blue is a folder, |green can be started, and |light blue is a link. |It's only paint. The file itself has no colour.", "")),
  ("Does ls change my files?", [B("ls", -5.0, 2.0, "0", (3.4, 1.6, 0.9), "blue", mono=True), W([[-3.2, 2.0, 0], [-1.6, 2.3, 0.1], [0.2, 2.0, 0]], "0.1", "green"), B("the list", 2.4, 2.0, "0.1", (4.2, 1.6, 0.9), "green", hot=["0.1"]), T("only reading", 2.4, 0.4, "0.1", 0.65, "green"), T("type it as often as you like", 0, -1.4, "0.2", 0.65)], "green",
    ("Can I break something with L S? No. |It only reads the list. |So type it as often as you want. Before every dangerous command, look first.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    B("drwxr-xr-x  2  asha  asha  4096  music", 0, 2.4, "0", (15.0, 1.4, 0.9), "steel", mono=True, h=0.6, until="1.0"), B("d", -6.2, 0.2, "0.1", (2.2, 1.6, 0.9), "blue", mono=True, h=1.1, until="1.0", hot=["0.1"]), T("a folder", -2.6, 0.2, "0.1", 0.9, "blue", until="1.0"),
    *[B(t, 0, 2.8 - i * 1.7, "1", (8.0, 1.2, 0.8), c, mono=True, until="2.0", hot=[h] if h else []) for i, (t, c, h) in enumerate([("ls -a", "steel", None), ("ls -lt", "green", "1.1"), ("ls -lh", "steel", None)])], T("t = time", 6.3, 1.1, "1.1", 0.65, "green", until="2.0"),
    lap([cmd("ls", "2", p="$"), line("", "2"), cmd("ls -a", "2.1", p="$"), line(".  ..  .config", "2.1", d=20, color="green")], at="2", x=0, s=1.2, fs=64)]),
  "Your turn. Question one. Look at this line. Is music a file or a folder? |The first sign is a D. It's a folder.",
  "Question two. Something was changed on your computer a minute ago. Which command shows it at the top? |Minus L T. T for time.",
  "Question three. L S shows nothing. What do you type before you believe it? |L S, minus a.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="folder", color="amber", at="0.1", lines=["a list of names", "and numbers"]), dict(big="ls", color="blue", at="0.2", lines=["reads the list,", "nothing more"]), dict(big="-l", color="violet", at="0.3", lines=["one more question", "for every name"]), dict(big="-a", color="red", at="0.4", lines=["also names", "with a dot"])]),
  "Let us put it together. |A folder is a list of names and numbers. |L S reads this list. |With minus L it asks for the card of every file. |And with minus a, it also shows the names with a dot.",
  "Now open your machine, go home, and type L S, minus, L A H. You'll be surprised how much is there.")
L.scene("end", "", dict(type="end", next="mkdir, touch, rmdir: make and remove"),
  "You can walk, and you can look around. Now it's time to build something. How do you make a new folder and a new file, and what does Linux write into the list at that moment? That's the next video. See you there.")
L.save()
