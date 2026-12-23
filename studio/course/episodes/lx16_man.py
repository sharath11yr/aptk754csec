"""Linux 16 - man and --help: how to learn any command alone."""
from lesson import Lesson
L = Lesson(__file__, "lx16", "man and --help", dict(
  title="man and --help: Learn Any Command on Your Own | Linux for Cyber Security 16",
  playlist="Linux for Cyber Security",
  description="""The same command stops one program on Linux, and nearly all programs on another system. How should you know? It is written in a book that is on your own computer. In this lesson you learn to read it.

In this lesson:
- Three ways to get help: --help, man, help
- How a manual page is built, and where you look first
- The secret language of the usage line: brackets, dots, and the bar
- The number behind the name: passwd(1) and passwd(5)
- How to find a command when you don't know its name
- Real applications: one name with two meanings, a page that asks you to paste a command, and an old tutorial that is wrong
- Four common doubts, and three practice questions

Commands in this lesson: man, man -k, man 5, --help, help, type

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["THE BOOK", "EXPERTS USE"], items=[dict(k="block", t="$ man ls", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="--help", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True)]),
  tags=["linux", "man command", "man pages", "linux help", "how to learn linux", "linux commands", "linux for beginners", "clickfix", "learn linux", "cyber security course"]))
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

L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("$ killall editor", 0, 3.2, "0.1", (8.4, 1.3, 0.9), "steel", mono=True), B("Linux", -4.8, 1.2, "0.2", (5.4, 1.2, 0.9), "green"), T("stops: editor", -4.8, 0.0, "0.2", 0.6, "green", d=10), B("Solaris", 4.8, 1.2, "0.3", (5.4, 1.2, 0.9), "red"), T("stops: nearly everything", 4.8, 0.0, "0.3", 0.55, "red", d=10), T("where is this written?", 0, -1.7, "1.0", 0.7, "amber")]),
  "Here's a small command. |Kill all, editor. |On Linux, it stops every program with the name editor. On Solaris, another system of the Unix family, |it stops nearly everything. The whole machine goes down.",
  "|Where can you read this, before it happens? In a book. It's on your own computer, it needs no internet, and most beginners never open it.")
L.scene("title", "", dict(type="title", text="man and --help", n=16, at="0.1"),
  "Lesson sixteen. |Learn any command alone.")
L.scene("three", "Three ways to get help", dict(type="stage", acc="green", items=[
    *[B(t, -5.6 + i * 5.6, 2.2, a, (5.0, 2.2, 1.0), c, mono=True, sub=u, hot=[a], h=0.75) for i, (t, u, a, c) in enumerate([("ls --help", "short, from the program", "0.1", "blue"), ("man ls", "the whole manual", "0.2", "green"), ("help cd", "for parts of the shell", "0.3", "violet")])], T("$ type cd   tells you which kind it is", 0, -0.4, "1.1", 0.6, "amber")]),
  "There are three ways. |Minus minus help. You ask the program itself, and it gives you a short list. |Man, and the name. Man is short for manual. That's the whole book. And |help, for commands that are not programs, but parts of the shell.",
  "Do you remember C D? There's no program behind it, the shell does it itself. So you take help. And if you're not sure, |type tells you what kind of command it is.")
L.scene("page", "How a manual page is built", dict(type="stage", acc="blue", items=[
    dict(k="block", t="", pos=[-3.6, 0.9, 0], size=[8.6, 6.0, 0.5], color="steel", at="0"), *[T(t, -3.6, 3.3 - i * 1.15, a, 0.55, c, z=0.8) for i, (t, a, c) in enumerate([("NAME", "0.1", "green"), ("SYNOPSIS", "0.2", "amber"), ("DESCRIPTION", "0.3", "blue"), ("EXAMPLES", "0.4", "violet"), ("SEE ALSO", "0.5", "white")])], *[T(t, 4.8, 3.3 - i * 1.15, a, 0.48) for i, (t, a) in enumerate([("what is it?", "0.1"), ("how do I write it?", "0.2"), ("every option", "0.3"), ("sometimes: read this first", "0.4"), ("related commands", "0.5")])]]),
  "Every page is built in the same way. |Name. One line, what is it? |Synopsis. How do you write it? |Description. Every option, one after the other. |Examples, if you're lucky. Look there first. And |see also, the neighbours of this command.",
  "And you don't read it from the first to the last word. Nobody does. It's a dictionary, not a novel. You open it, search, and leave. And you know how, because the page opens in less. Slash to search, Q to quit.")
L.scene("syn", "The secret language of the usage line", dict(type="stage", acc="amber", items=[
    B("cp [OPTION]... SOURCE DEST", 0, 3.2, "0", (13.0, 1.4, 0.9), "steel", mono=True), *[B(t, -5.6 + i * 5.6, 1.0, a, (4.9, 1.6, 0.9), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("[  ]", "you may, or not", "0.1", "blue"), ("...", "one, or many", "0.2", "violet"), ("SOURCE", "you must. your word", "0.3", "red")])], B("cp  -p  a.txt  backup/", 0, -1.2, "1.0", (11.0, 1.2, 0.9), "green", mono=True, hot=["1.0"]), T("a | b    this one, or that one", 0, -2.3, "1.1", 0.42, "soft", mono=True)]),
  "The synopsis looks like a secret language. But it has only a few rules. |Square brackets mean, you may write it, or not. |Three dots mean, one or many. And |a word in capital letters, without brackets, is a must. You put your own word there.",
  ("So this line says, C P, some options if you want, then a source, then a goal. |And that's a correct sentence. |If you see a bar between two things, then it's this one or that one.", "[ ] = may    ... = many    WORD = must, yours"))
L.scene("num", "The number behind the name", dict(type="stage", acc="violet", items=[
    B("passwd", 0, 3.3, "0", (5.0, 1.2, 0.9), "steel", mono=True), W([[-1.6, 2.6, 0], [-3.0, 2.2, 0.1], [-4.4, 1.9, 0]], "0.1", "green"), W([[1.6, 2.6, 0], [3.0, 2.2, 0.1], [4.4, 1.9, 0]], "0.2", "amber"), B("passwd(1)", -4.8, 1.1, "0.1", (6.0, 1.5, 0.9), "green", mono=True, sub="the command", hot=["0.1"]), B("passwd(5)", 4.8, 1.1, "0.2", (6.0, 1.5, 0.9), "amber", mono=True, sub="the file /etc/passwd", hot=["0.2"]),
    T("$ man 5 passwd", 0, -0.7, "1.0", 0.75, "amber", mono=True), T("1 commands     5 files     8 for administrators", 0, -1.9, "1.1", 0.5, "soft")]),
  "On the first line of every page, there's a number in brackets. Why? The manual has several parts, and a name can be in two of them. |Passwd with a one is the command that changes your password. |Passwd with a five is the file, and what every column in it means.",
  ("If you want the second one, |write the number in between. Man, five, passwd. |One is commands, five is files, eight is commands for administrators. These three are enough. The first manual, from nineteen seventy one, already had such parts.", "man 5 passwd = the file, not the command"))
L.scene("search", "You don't know the name?", dict(type="stage", acc="blue", items=[
    lap([cmd('man -k "disk space"', "0.1", p="$"), line("df (1) - report disk space usage", "0.2", color="green", hl="0.2"), line("du (1) - estimate file space usage", "0.2", d=10, color="green")], x=-2.6, s=1.2, fs=48), T("k = keyword", 6.0, 2.4, "0.1", 0.6, "amber"), T("now read:  man df", 6.0, 0.8, "1.0", 0.5, "green")]),
  "And if you don't even know what the command is called? You want to see how much space is on the disk. |Man, minus K, and your word. K for keyword. Linux searches the first line of all manual pages, |and gives you the ones that fit.",
  "|Then you open the page of the one you like. And that's the whole way, from a question to a command that you've never seen before.")
L.scene("method", "Four steps with any new command", dict(type="stage", acc="green", items=[
    *[B(t, -6.3 + i * 4.2, 2.2, a, (3.8, 1.9, 0.9), c, sub=u, hot=[a], h=0.5) for i, (t, u, a, c) in enumerate([("NAME", "what is it?", "0.1", "blue"), ("options", "/ -r", "0.2", "amber"), ("sandbox", "try in a test folder", "0.3", "green"), ("for real", "now you know it", "0.4", "violet")])], T("$ man rm      /-r      q", 0, -0.2, "1.0", 0.7, "amber", mono=True), T("ten seconds", 0, -1.5, "1.1", 0.6, "green")]),
  "So this is how experts meet a new command. |One, the name line. What is it? |Two, look up every option that you want to write. |Three, try it in a folder with files that you don't need. |And four, only then, for real.",
  "For example, R M. |Man, R M, slash, minus R, and there it stands. Remove directories and their contents recursively. Then Q. |Ten seconds. That's cheaper than a lost folder.")

L.scene("app1", "Real application 1: one name, two meanings", dict(type="stage", acc="red", items=[
    B("Linux", -4.8, 3.2, "0", (6.0, 1.0, 0.8), "green"), *[B(t, -4.8, 2.0 - i * 1.05, "0", (5.0, 0.85, 0.6), "steel", mono=True, d=i * 3, until="0.1" if i == 1 else None) for i, t in enumerate(["web server", "editor", "database"])], T("stopped", -4.8, 0.95, "0.1", 0.5, "red"),
    B("Solaris", 4.8, 3.2, "0", (6.0, 1.0, 0.8), "amber"), *[B(t, 4.8, 2.0 - i * 1.05, "0", (5.0, 0.85, 0.6), "steel", mono=True, until="0.2") for i, t in enumerate(["web server", "editor", "database"])], *[T("stopped", 4.8, 2.0 - i * 1.05, "0.2", 0.5, "red", d=i * 5) for i in range(3)], T("made for the shutdown of the machine", 4.8, -1.0, "0.3", 0.42, "amber"), T('man: "may not have the desired effect', 0, -1.95, "1.1", 0.4, mono=True), T('on non-Linux systems"', 0, -2.6, "1.1", 0.4, mono=True)]),
  "Application one, the story from the beginning. On Linux, kill all |stops programs by their name. On Solaris, the word is meant literally. |It stops everything that you may stop. |It was made for the moment when the machine shuts down. An administrator who came from Linux could learn that in a very hard way.",
  "And the Linux manual page |warns you about exactly this. It says, on other systems, this may not have the desired effect. So on a machine that you don't know, first read the page that's on this machine.")
L.scene("app2", "Real application 2: a page asks you to paste a command", dict(type="stage", acc="violet", items=[
    B("I am not a robot", -4.6, 3.0, "0", (7.0, 1.2, 0.9), "blue", sub="to continue, paste this into your terminal"), B("curl ... | bash", -4.6, 1.0, "0.1", (7.0, 1.2, 0.9), "red", mono=True, hot=["0.1", "1.0"]), T("you attack yourself", -4.6, -0.4, "0.2", 0.6, "red"), *[T(t, 5.0, 3.0 - i * 1.3, a, 0.52, c) for i, (t, a, c) in enumerate([("man curl: gets a file", "1.0", "amber"), ("| bash: starts it, unread", "1.1", "red"), ("a real test never", "1.2", "green"), ("needs your terminal", "1.2", "green")])]]),
  "Application two. A website says, prove that you're not a robot. Copy this line, |paste it into your terminal, and press enter. The trick is called ClickFix. Microsoft has watched it since early twenty twenty four, and reports attacks on thousands of devices, every day. |No virus has to break in. The person starts it with their own hands.",
  ("How do you protect yourself? Read before you paste. |What does the first word do? It gets something from the internet. |And the second half starts it, before anybody has read it. |No real test needs your terminal. So close the page.", "Never paste a command that you can't explain"))
L.scene("app3", "Real application 3: the old tutorial", dict(type="stage", acc="amber", items=[
    B("tutorial from the internet", -4.8, 3.0, "0", (7.2, 1.2, 0.9), "steel", sub="cp -n:  don't write over"), B("your machine, today", 4.8, 3.0, "0.1", (6.6, 1.2, 0.9), "green", sub="another version"), B("cp: warning: behavior of -n is non-portable", 0, 1.0, "0.2", (15.0, 1.2, 0.9), "amber", mono=True, h=0.48, hot=["0.2"]), T("and may change in future;  use --update=none", 0, -0.2, "0.2", 0.46, "amber", mono=True, d=12), T("the manual on your machine fits your version", 0, -1.7, "1.1", 0.55, "green")]),
  "Application three. You find a tutorial. It says, C P, minus N, and nothing is written over. It was right, when it was written. But |your machine has another version. On my test machine today, with this option, |Linux warned me. The behaviour may change, please use another option.",
  ("The internet doesn't know your version, and an A I can be wrong, too. |But the manual on your machine was installed together with the command. So it fits. That's why it's always the last word.", "Internet for the idea, man for the truth"))

L.doubts(
  ("man says: No manual entry", [B("$ man cd", -4.6, 2.6, "0", (5.6, 1.4, 0.9), "red", mono=True, sub="No manual entry"), T("a part of the shell:  help cd", 3.6, 3.0, "0.1", 0.5, "green"), T("a small system: pages not installed", 3.6, 1.8, "0.2", 0.45, "amber"), T("then  --help  still works", 0, 0.0, "0.3", 0.65, "blue")], "red",
    ("Man says, no manual entry. Why? |Perhaps it's a part of the shell. Then type help. |Or the system is very small, and the pages were left out, as in many containers. |Minus minus help still works there.", "")),
  ("It's all in difficult English", [B("NAME", -5.6, 2.4, "0.1", (4.4, 1.5, 0.9), "green", hot=["0.1"]), B("one option", 0, 2.4, "0.2", (4.8, 1.5, 0.9), "amber", mono=True, hot=["0.2"]), B("EXAMPLES", 5.6, 2.4, "0.3", (4.4, 1.5, 0.9), "violet", hot=["0.3"]), T("$ man -k  and  tldr  help, too", 0, 0.4, "0.4", 0.55, "soft")], "blue",
    ("It's so difficult to read! Then don't read all of it. |The first line. |The one option that you need. |And the examples. |There's also a free project, called too long, didn't read. It shows only examples, and it's a good start.", "")),
  ("Do experts know everything by heart?", [B("know", -4.6, 2.4, "0.1", (5.6, 1.6, 0.9), "blue", sub="maybe 30 commands"), B("look up", 4.6, 2.4, "0.2", (5.6, 1.6, 0.9), "green", sub="all the others, every day", hot=["0.2"]), T("knowing where is enough", 0, 0.3, "0.2", 0.7, "green", d=14)], "green",
    ("Do experts know all of this by heart? No. |They use a few commands every day. |Everything else, they look up. That's not a weakness. That's the job.", "")),
  ("-h or --help?", [B("--help", -4.6, 2.4, "0.1", (5.6, 1.6, 0.9), "green", mono=True, sub="nearly always", hot=["0.1"]), B("-h", 4.6, 2.4, "0.2", (5.6, 1.6, 0.9), "red", mono=True, sub="can mean something else", hot=["0.2"]), T("ls -h = sizes for humans", 0, 0.4, "0.3", 0.65, "amber", mono=True)], "amber",
    ("Minus H, or minus minus help? |The long one works nearly always. |The short one can mean something else. |With L S, it means sizes for humans. So take the long one.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    B("mkdir [OPTION]... DIRECTORY...", 0, 2.6, "0", (14.0, 1.4, 0.9), "steel", mono=True, until="1.0"), T("many folders in one line?", 0, 1.0, "0", 0.6, until="1.0", d=10), T("yes: three dots", 0, -0.4, "0.1", 0.9, "green", until="1.0"),
    T("what do the columns of /etc/passwd mean?", 0, 2.6, "1", 0.65, until="2.0"), B("$ man 5 passwd", 0, 0.8, "1.1", (8.6, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    T("a page wants you to paste a command", 0, 2.6, "2", 0.65), T("read it, or close it", 0, 0.8, "2.1", 0.95, "red")]),
  "Your turn. Question one. Look at this line. Can M K DIR make many folders at once? |Yes. After the word directory there are three dots.",
  "Question two. You want to know what the columns in the file E T C, passwd mean. |Man, five, passwd. Five for files.",
  "Question three. A website wants you to paste a line into your terminal. What do you do? |If you can't explain every word of it, close the page.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="--help", color="blue", at="0.1", lines=["short, from the", "program itself"]), dict(big="man", color="green", at="0.2", lines=["the whole book,", "/ and q"]), dict(big="[ ] ...", color="amber", at="0.3", lines=["may, and many"]), dict(big="man -k", color="violet", at="0.4", lines=["search without", "the name"])]),
  "Let us put it together. |Minus minus help is the short answer. |Man is the whole book, on your machine, for your version. |Brackets mean may, dots mean many. |And minus K searches when you don't know the name.",
  "Now open the page of L S. Find one option that you didn't know, and try it. Do that once a day, and you're on the way to being an expert.")
L.scene("end", "", dict(type="end", next="Input, output and error: > >> 2>"),
  "This was the first big part of the course. You can walk, look, build, copy, search, and help yourself. Now the real power begins. We'll connect commands with each other. It starts with one small arrow. That's the next video. See you there.")
L.save()
