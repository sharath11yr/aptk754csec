"""Linux 15 - find and locate: walk through the tree, or ask a list."""
from lesson import Lesson
L = Lesson(__file__, "lx15", "find and locate", dict(
  title="find and locate: Search the Whole Computer | Linux for Cyber Security 15",
  playlist="Linux for Cyber Security",
  description="""Your computer has hundreds of thousands of files, and you don't remember where you saved one of them. One command walks through more than eight thousand folders in less than a second. And it can search for things that no search window on your desktop knows.

In this lesson:
- find: where, what, and then what to do
- How find really walks through the tree
- Search by name, by kind, by size and by time
- Why the star needs quotation marks
- What to do with the results: -exec and -delete, and a safe order
- locate: fast, because it asks yesterday's list
- Real applications: a server that cleans itself every 30 minutes, a list of the most powerful programs, and the search after a break-in
- Four common doubts, and three practice questions

Commands in this lesson: find, locate, updatedb

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["ONE SECOND,", "8,000 FOLDERS"], items=[dict(k="block", t="$ find", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="where?", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0")]),
  tags=["linux", "find command", "locate command", "search files linux", "find by size", "linux commands", "linux for beginners", "suid", "learn linux", "cyber security course"]))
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

N = {"shop": (0, 3.3), "img": (-5.6, 1.5), "log": (0, 1.5), "old.txt": (5.6, 1.5), "cat.jpg": (-5.6, -0.4), "big.log": (-1.9, -0.4), "B.TXT": (2.4, -0.4)}
E = [("shop", "img"), ("shop", "log"), ("shop", "old.txt"), ("img", "cat.jpg"), ("log", "big.log"), ("log", "B.TXT")]
def tree(at="0", col={}, hot={}, **k):
    return [*[W([[N[a][0], N[a][1] - 0.4, 0], [(N[a][0] + N[b][0]) / 2, (N[a][1] + N[b][1]) / 2, 0.1], [N[b][0], N[b][1] + 0.4, 0]], at, "steel", r=0.04, **k) for a, b in E],
            *[B(n, x, y, at, (3.4, 0.85, 0.6), col.get(n, "blue" if n in ("shop", "img", "log") else "steel"), mono=True, hot=[hot[n]] if n in hot else [], **k) for n, (x, y) in N.items()]]
def ball(stops, at0="0"):
    return dict(k="person", pos=[N["shop"][0] + 2.3, N["shop"][1], 0.9], at=at0, color="amber", s=0.5, to=[dict(at=a, d=d, pos=[N[n][0] + 2.0, N[n][1], 0.9], len=12) for n, a, d in stops])
L.scene("hook", "", dict(type="stage", acc="amber", items=[
    *[B("", -7.4 + (i % 11) * 1.48, 3.2 - (i // 11) * 1.15, "0", (1.25, 0.85, 0.5), "green" if i == 29 else "steel", d=i // 2, hot=["1.0"] if i == 29 else []) for i in range(44)], T("where did I save it?", 0, -1.8, "0.1", 0.7, "amber", until="1.0"), T("8,000 folders in less than a second", 0, -1.8, "1.0", 0.65, "green")]),
  "Hundreds of thousands of files are on your computer. And last week, you saved one of them. |Where was it?",
  "I tested it on a normal machine. One command walked through |more than eight thousand folders in about a third of a second. And it doesn't only know names. It can find what's too big, what's too old, and what was changed last night.")
L.scene("title", "", dict(type="title", text="find and locate", n=15, at="0.1"),
  "Lesson fifteen. |Search the whole tree.")
L.scene("form", "find: where, what", dict(type="stage", acc="green", items=[
    B("find", -6.4, 2.6, "0.1", (3.2, 1.5, 0.9), "green", mono=True), B("shop", -2.4, 2.6, "0.2", (3.6, 1.5, 0.9), "blue", mono=True, sub="where to start", hot=["0.2"]), B('-name "*.txt"', 3.8, 2.6, "0.3", (7.6, 1.5, 0.9), "amber", mono=True, sub="what it looks like", hot=["0.3"]), T("shop/old.txt", -1.0, 0.4, "1.0", 0.7, "green", mono=True), T("shop/a.txt", -1.0, -0.6, "1.0", 0.7, "green", mono=True, d=10), T("the full way, not only the name", 0, -1.9, "1.1", 0.5, "soft")]),
  "Think of a sentence. |Find, then |where to start, then |what are you looking for? So here, find, in the folder shop, everything with a name that ends in dot T X T.",
  "|And here's the answer. |You don't only get the name, you get the whole way to it. So you know where it is.")
L.scene("walk", "How it walks through the tree", dict(type="stage", acc="blue", items=[
    *tree(hot={"shop": "0.1", "img": "0.2", "cat.jpg": "0.2", "log": "0.3", "big.log": "0.3"}), ball([("img", "0.2", 0), ("cat.jpg", "0.2", 22), ("img", "0.3", 0), ("log", "0.3", 16), ("big.log", "0.3", 32), ("B.TXT", "0.3", 48)]), T("nothing prepared: it looks at the real tree", 0, -1.9, "1.1", 0.55, "green")]),
  "What does it do inside? No magic. It starts at |the folder that you gave. It reads the list, you know this from lesson eight. Is there a folder in it? Then |it goes in, reads this list too, and comes back. |Then the next folder, down to the last leaf. And at every name it asks, does this fit?",
  ("So find has no secret index. |It looks at the real tree, at this moment. That's why it's always right. And that's why it takes longer when you start at the root.", "find walks. Every list, every name, now"))
L.scene("tests", "What it can ask", dict(type="stage", acc="violet", items=[
    *[B(t, -4.6 + (i % 2) * 9.2, 3.0 - (i // 2) * 1.75, a, (7.6, 1.4, 0.9), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([('-iname "b.txt"', "big or small letters", "0.1", "blue"), ("-type d", "folders.   f = files", "0.2", "violet"), ("-size +100M", "more than 100 megabytes", "0.3", "amber"), ("-mtime -1", "changed in the last 24 hours", "0.4", "green"), ("-user asha", "belongs to asha", "1.1", "blue")])], T("-type f -size +100M", 4.6, -0.5, "1.2", 0.6, "green", mono=True), T("both must be true", 4.6, -1.4, "1.2", 0.48, "soft")]),
  "And now the beautiful part. Find reads the card of every file, the inode. So it can ask for everything on the card. |Name, but big and small letters don't matter. |Only folders, or only files. |Everything over a hundred megabytes. |Everything that was changed in the last twenty four hours.",
  "|Everything that belongs to a person. And |you can put them together. Files, and over a hundred megabytes. Then both must be true.")
L.scene("quote", "Why the star needs quotation marks", dict(type="stage", acc="red", items=[
    B("find . -name *.txt", -3.4, 3.0, "0", (9.6, 1.2, 0.9), "red", mono=True), B("shell", -5.4, 1.2, "0.1", (4.0, 1.2, 0.9), "blue", hot=["0.1"]), B("find . -name a.txt b.txt", 2.6, 1.2, "0.2", (10.4, 1.2, 0.9), "red", mono=True, h=0.55), W([[-3.3, 1.2, 0], [-3.0, 1.3, 0.1], [-2.7, 1.2, 0]], "0.2", "red"), T("paths must precede expression", 2.6, 0.0, "0.3", 0.5, "red", mono=True), B('find . -name "*.txt"', -3.0, -1.5, "1.1", (10.4, 1.2, 0.9), "green", mono=True, hot=["1.1"]), T("the star arrives", 5.6, -1.5, "1.1", 0.55, "green")]),
  "There's one trap that catches everybody. If you write the star without quotation marks, |the shell reads it first. You know it from lesson two, the shell cuts and prepares the line. It puts in |the names of this folder. And find gets something that you never typed, and |gives you a strange error.",
  ("|With quotation marks, the shell keeps its hands off, and the star arrives at find.", 'Always:  -name "*.txt"'))
L.scene("exec", "Do something with the results", dict(type="stage", acc="amber", items=[
    B('find . -name "*.txt"', -3.6, 3.0, "0", (10.0, 1.2, 0.9), "steel", mono=True), B("-exec ls -l {} \\;", 0, 1.3, "0.1", (9.0, 1.3, 0.9), "blue", mono=True, hot=["0.1"]), T("{}  = the file that was found", -3.8, 0.0, "0.2", 0.5, "amber"), T("\\;  = end of the command", 4.4, 0.0, "0.3", 0.5, "soft"), B("-delete", -4.6, -1.6, "1.1", (5.4, 1.2, 0.9), "red", mono=True, hot=["1.1"]), T("always the last word, and only after a look", 3.8, -1.6, "1.2", 0.42, "red")]),
  "Finding is only half of it. You can say what should happen with every hit. |Exec, and a command. |The two curly brackets are the place for the name of the file. |And this end sign says, here the command is over.",
  ("There's also |minus delete. Be careful. |First run the line without it, and look at the list. If it's right, arrow up, and write delete at the very end. If you write it at the beginning, it deletes before it has asked anything.", "First look, then add -delete"))
L.scene("locate", "locate: ask yesterday's list", dict(type="stage", acc="green", items=[
    B("find", -4.8, 3.0, "0", (5.4, 1.1, 0.9), "blue", mono=True), T("walks now", -4.8, 1.9, "0", 0.5, "blue"), B("locate", 4.8, 3.0, "0.1", (5.4, 1.1, 0.9), "green", mono=True), B("the list", 4.8, 1.4, "0.2", (5.4, 1.2, 0.9), "amber", sub="made once a day", hot=["0.2"]), T("a file from 5 minutes ago?", 0, -0.4, "1.0", 0.6), T("find: yes", -4.8, -1.6, "1.1", 0.6, "green"), T("locate: not yet", 4.8, -1.6, "1.2", 0.6, "red"), ]),
  "There's a second command, |locate. It doesn't walk at all. |Once a day, a program writes a list of all names on the computer. Locate only looks into this list. That's like the index at the end of a book. So it's even faster, for the whole computer.",
  ("But think. |You saved a file five minutes ago. |Find sees it. |Locate doesn't, because the list is from last night. You can renew it with, sudo, update D B. On many systems, you have to install locate first.", "find = now, exact.   locate = list, fast"))

L.scene("app1", "Real application 1: a server that cleans itself", dict(type="stage", acc="blue", items=[
    B("every 30 minutes", -5.0, 3.0, "0.1", (6.0, 1.2, 0.9), "violet", hot=["0.1"]), *[B("", -7.0 + i * 1.0, 1.4, "0", (0.85, 0.85, 0.6), "amber" if i % 3 else "green", d=i * 2, until="0.3" if i % 3 else None) for i in range(15)], T("one small file for every visitor", 0, 0.3, "0", 0.5, "soft"), B("find ... older than 24 minutes ... -delete", 0, -1.0, "0.2", (14.0, 1.2, 0.9), "green", mono=True, h=0.5, hot=["0.2"]), T("6 million files: when nobody cleans", 0, -2.3, "1.0", 0.5, "red")]),
  "Application one. Many websites write a small file for every visitor, so that they remember who you are. On Debian and Ubuntu, a timer starts |every thirty minutes. And what does it start? In the heart of it is |find. It looks for session files that are older than normally twenty four minutes, and |deletes them.",
  "Do you remember |the server with six million files, from the last lesson? That's what happens when this cleaning is missing. A search that runs by itself is a tool that keeps servers alive.")
L.scene("app2", "Real application 2: the most powerful programs", dict(type="stage", acc="violet", items=[
    B("$ find / -perm -4000 -type f", 0, 3.2, "0.1", (12.6, 1.2, 0.9), "steel", mono=True, hot=["0.1"]), *[B(t, -6.0 + i * 4.0, 1.4, "0.2", (3.6, 1.1, 0.8), "green", mono=True, d=i * 6) for i, t in enumerate(["sudo", "passwd", "mount", "su"])], T("known: good", 0, 0.3, "0.2", 0.5, "green", d=30), B("/tmp/.x", 0, -0.8, "1.1", (4.6, 1.1, 0.8), "red", mono=True, hot=["1.1"]), T("why is this here?", 5.6, -0.8, "1.1", 0.5, "red"), T("whoever runs this search is seen, too", 0, -2.1, "1.2", 0.45, "amber")]),
  "Application two. A few programs may work with the rights of root, no matter who starts them. You'll learn it in lesson twenty seven. For attackers, they're gold. So a security check, like the famous C I S list, says, |find all of them, and look at every one. On a fresh system, |you know them all.",
  ("And then one day, |there's a new one, in a strange place. That's a case for you. By the way, attackers use the same search. So |security programs also raise an alarm when somebody who never does it, suddenly looks for this.", "Know your normal list, then the new one stands out"))
L.scene("app3", "Real application 3: the morning after a break-in", dict(type="stage", acc="red", items=[
    B("website", -5.2, 3.0, "0", (5.4, 1.2, 0.9), "blue", sub="8,000 files"), B("$ find /var/www -type f -mtime -1", 2.6, 3.0, "0.1", (10.0, 1.2, 0.9), "steel", mono=True, h=0.5, hot=["0.1"]), B("img/logo.php", 0, 1.1, "0.2", (6.4, 1.2, 0.9), "red", mono=True, sub="changed at 3 in the night", hot=["0.2"]), T("a program, between the pictures?", 0, -0.2, "0.2", 0.5, "red", d=16), T("times can lie: compare with a clean copy", 0, -1.8, "1.1", 0.55, "green")]),
  "Application three. Something strange happened on a website last night. It has eight thousand files. Where do you start? The team asks, |which files were changed in the last twenty four hours? The answer is short. |A P H P file, in the folder for pictures, changed at three in the night. Programs don't belong there.",
  ("Such a hidden file is called a web shell. A guide of the American N S A says, start with strange times. But you know that |times can be set by hand. So the best way is to compare all files with a clean copy.", "Start with the time, prove it with a clean copy"))

L.doubts(
  ("I get: Permission denied, hundreds of times", [lap([cmd('find / -name "a.txt"', "0", p="$"), line("find: '/root': Permission denied", "0", d=16, color="red"), line("find: '/etc/ssl/private': ...", "0", d=22, color="red")], x=-3.0, s=1.2, fs=48), T("closed doors: it goes on", 5.8, 2.2, "0.1", 0.45, "amber"), T("2>/dev/null", 6.0, 0.8, "0.2", 0.65, "green", mono=True), T("throw errors away", 6.0, -0.2, "0.2", 0.42, "soft")], "red",
    ("I get permission denied, hundreds of times! That's normal. |Some folders are closed for you. Find tells you, and goes on. |With this at the end, you throw the error messages away. Lesson seventeen explains it.", "")),
  ("find or locate: which one?", [B("find", -4.6, 2.6, "0.1", (6.0, 1.7, 0.9), "blue", mono=True, sub="new, exact, size, time", hot=["0.1"]), B("locate", 4.6, 2.6, "0.2", (6.0, 1.7, 0.9), "green", mono=True, sub="only the name, very fast", hot=["0.2"]), T("security work: find", 0, 0.4, "0.3", 0.7, "amber")], "blue",
    ("Which one should I take? |Find, when it's new, or when you ask for size, time or owner. |Locate, when you only know a part of the name. |For security work, it's nearly always find.", "")),
  ("Can it search inside the files?", [B("find", -4.6, 2.4, "0.1", (5.6, 1.6, 0.9), "blue", mono=True, sub="the name and the card"), B("grep", 4.6, 2.4, "0.2", (5.6, 1.6, 0.9), "amber", mono=True, sub="the text inside", hot=["0.2"]), T("lesson 19", 4.6, 0.8, "0.2", 0.55, "soft")], "amber",
    ("Can find search for a word inside the files? No. |It reads names and cards. |For the text inside, there's grep. That's lesson nineteen.", "")),
  ("What does the plus and the minus mean?", [T("-mtime -7", -5.0, 2.8, "0.1", 0.9, "green", mono=True), T("less than 7 days ago", -5.0, 1.6, "0.1", 0.5), T("-mtime +7", 5.0, 2.8, "0.2", 0.9, "amber", mono=True), T("more than 7 days ago", 5.0, 1.6, "0.2", 0.5), T("the same for size", 0, -0.2, "0.3", 0.6, "soft")], "violet",
    ("What do plus and minus mean? |Minus seven, less than seven days ago. So, new. |Plus seven, more than seven days. So, old. |With the size, it's the same. Plus is more, minus is less.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("all pictures  .jpg  in your home", 0, 2.8, "0", 0.7, until="1.0"), B('find ~ -name "*.jpg"', 0, 0.8, "0.1", (10.6, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    T("the disk is full: files over 1 GB", 0, 2.8, "1", 0.7, until="2.0"), B("sudo find / -type f -size +1G", 0, 0.8, "1.1", (13.0, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    T("saved 2 minutes ago: locate finds nothing", 0, 2.8, "2", 0.6), T("the list is from last night", 0, 1.0, "2.1", 0.8, "amber"), T("take find", 0, -0.6, "2.1", 0.7, "green", d=16)]),
  "Your turn. Question one. You want all J P G pictures in your home. |Find, the wave, minus name, and the star in quotation marks.",
  "Question two. The disk of your server is full. How do you find the giants? |Type F, and size, plus one G. One line, and you see them all.",
  "Question three. You saved a file two minutes ago, and locate doesn't find it. Is it lost? |No. The list is from last night. Take find.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="find", color="blue", at="0.1", lines=["where, what:", "walks the tree"]), dict(big="tests", color="violet", at="0.2", lines=["name, type, size,", "time, owner"]), dict(big="-exec", color="amber", at="0.3", lines=["do something", "with each hit"]), dict(big="locate", color="green", at="0.4", lines=["asks the list", "of last night"])]),
  "Let us put it together. |Find walks through the real tree. |It can ask for everything that's on the card. |It can do something with every hit. |And locate only asks a list, very fast, but from yesterday.",
  "Now find the biggest file in your home. I promise, you'll be surprised.")
L.scene("end", "", dict(type="end", next="man and --help: learn any command alone"),
  "We've learned many commands. But Linux has thousands, and nobody knows them all. So how do the experts do it? They have a book that's always open. That's the next video. See you there.")
L.save()
