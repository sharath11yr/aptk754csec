"""Linux 22 - Variables, PATH and environment: which program really starts when you type a name?"""
from lesson import Lesson
L = Lesson(__file__, "lx22", "Variables and PATH", dict(
  title="Variables, PATH and Environment: Which Program Really Starts? | Linux for Cyber Security 22",
  playlist="Linux for Cyber Security",
  description="""You type ls. But who says that the real ls starts, and not another program with the same name? One line of text decides it, and it is called PATH. In this lesson you learn to read it, to change it, and to protect it.

In this lesson:
- A variable: a name with a value, and why there must be no space
- export: what a child inherits, and what it doesn't
- PATH: the list of folders that the shell searches, from left to right
- command not found: what it really means
- A fake ls in a test folder: how an attack on PATH works, and how you see it
- .bashrc: make it stay
- Real applications: one program for test and real life, the stolen environment of 2021, and why sudo brings its own PATH
- Four common doubts, and three practice questions

Commands in this lesson: name=value, echo $name, export, env, type -a, PATH, source ~/.bashrc

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHICH ls", "IS REAL?"], items=[dict(k="block", t="ls", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, h=1.1), dict(k="block", t="ls", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400, h=1.1)]),
  tags=["linux", "environment variables", "PATH variable", "path hijacking", "export", "bashrc", "command not found", "linux for beginners", "learn linux", "cyber security course"]))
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

def link(x0, x1, y, at="0", c="amber", **k): return W([[x0, y, 0], [(x0 + x1) / 2, y + 0.12, 0.1], [x1, y, 0]], at, c, **k)
L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("$ ls", 0, 3.3, "0", (4.4, 1.2, 0.9), "steel", mono=True), W([[-1.4, 2.6, 0], [-3.0, 2.2, 0.1], [-4.4, 1.9, 0]], "0.1", "green"), W([[1.4, 2.6, 0], [3.0, 2.2, 0.1], [4.4, 1.9, 0]], "0.1", "red", d=10), B("ls", -4.8, 1.0, "0.1", (5.0, 1.6, 0.9), "green", mono=True, sub="shows your files"), B("ls", 4.8, 1.0, "0.1", (5.0, 1.6, 0.9), "red", mono=True, sub="steals your files", d=10), T("same name. who decides?", 0, -1.0, "1.0", 0.7, "amber")]),
  "You type L S, as you've done a hundred times. But imagine, |there are two programs with this name on the computer. One shows your files. The other one steals them.",
  "|Which one starts? Who decides that? One single line of text. Everybody can read it, and you can change it. But most people have never looked at it.")
L.scene("title", "", dict(type="title", text="Variables and PATH", n=22, at="0.1"),
  "Lesson twenty two. |Variables, PATH, and the environment.")
L.scene("var", "A variable: a name with a value", dict(type="stage", acc="blue", items=[
    lap([cmd("name=asha", "0.1", p="$"), cmd("echo $name", "0.2", p="$"), line("asha", "0.2", d=16, color="green", hl="0.2"), line("", "1.0"), cmd("name = asha", "1.0", p="$"), line("name: command not found", "1.0", d=18, color="red")], x=-3.0, s=1.2, fs=54), B("name", 5.8, 2.8, "0.1", (4.0, 1.1, 0.9), "blue", mono=True), B("asha", 5.8, 1.5, "0.1", (4.0, 1.1, 0.9), "green", mono=True, d=10), T("$ = give me the value", 5.8, 0.2, "0.2", 0.42, "amber"), T("no spaces around =", 5.8, -1.0, "1.1", 0.45, "red")]),
  "A variable is like a box with a label. |On the label is a name, and in the box is a value. Name, equals, Asha. |And with a dollar in front, you say, give me what's in the box.",
  ("One mistake happens to everybody. |With a space around the equals sign, you get an error. Why? The shell cuts the line at the spaces, you know that. |So it thinks that name is a command, and wants to start it.", "name=value, without a space"))
L.scene("export", "export: what a child inherits", dict(type="stage", acc="green", items=[
    B("shell", 0, 3.2, "0", (6.4, 1.3, 0.9), "blue", sub="name=asha"), W([[-1.6, 2.5, 0], [-3.0, 2.0, 0.1], [-4.4, 1.6, 0]], "0.1", "steel"), B("child program", -4.8, 0.8, "0.1", (5.6, 1.4, 0.9), "steel", sub="name = (nothing)", hot=["0.2"]), W([[1.6, 2.5, 0], [3.0, 2.0, 0.1], [4.4, 1.6, 0]], "1.0", "green"), B("child program", 4.8, 0.8, "1.0", (5.6, 1.4, 0.9), "green", sub="name = asha", hot=["1.0"]), T("$ export name", 4.8, -0.6, "1.0", 0.55, "green", mono=True), T("only from parent to child, never back", 0, -1.9, "1.1", 0.5, "amber")]),
  "Every program that you start is a child of the shell. |Does the child know your variables? |No. A normal variable stays in the shell. It's like a note on your own desk.",
  ("|With export, you put the note into the child's bag. Now every program that you start gets a copy. All these exported variables together are called the environment. |And it only goes from the parent to the child, never back.", "export = give it to the children"))
PF = ["/usr/local/bin", "/usr/bin", "/bin"]
L.scene("path", "PATH: the list of folders", dict(type="stage", acc="amber", items=[
    T("PATH=/usr/local/bin:/usr/bin:/bin", 0, 3.6, "0.1", 0.65, "amber", mono=True), *[B(t, -5.8 + i * 5.8, 1.6, "0.1", (5.0, 1.5, 0.9), "blue", mono=True, sub=u, d=i * 8, h=0.5, hot=[a]) for i, (t, u, a) in enumerate([(PF[0], "no ls here", "0.2"), (PF[1], "ls is here!", "0.3"), (PF[2], "not asked any more", "1.0")])], dict(k="person", pos=[-8.4, 2.9, 1.0], at="0.2", color="amber", s=0.42, to=[dict(at="0.2", d=6, pos=[-5.8, 2.45, 1.0], len=16), dict(at="0.3", pos=[0, 2.45, 1.0], len=18)]), T("the first one wins", 0, -0.2, "1.0", 0.75, "green"), T("in no folder?   command not found", 0, -1.7, "1.1", 0.55, "red")]),
  "And one of these variables is the most important one. PATH. |It holds a list of folders, with a colon between them. When you type L S, the shell goes through this list, from left to right. |Is there an L S in the first folder? No. |In the second one? Yes! It starts this one, and stops looking.",
  ("|So the first one wins. |And if there's no such program in any of these folders, you get the most famous message of Linux. Command not found. It doesn't mean that the program doesn't exist. It only means, not in my list.", "PATH: from left to right, the first hit wins"))
L.scene("fake", "A fake ls, in a test folder", dict(type="stage", acc="red", items=[
    lap([cmd("PATH=~/test:$PATH", "0.1", p="$"), cmd("ls", "0.2", p="$"), line("fake ls", "0.2", d=14, color="red", hl="0.2"), line("", "1.0"), cmd("type -a ls", "1.0", p="$"), line("ls is /home/asha/test/ls", "1.0", d=16, color="red"), line("ls is /usr/bin/ls", "1.0", d=22, color="green")], x=-3.0, s=1.2, fs=50), T("a folder in front", 6.0, 2.8, "0.1", 0.5, "amber"), T("wins!", 6.0, 1.7, "0.2", 0.8, "red"), T("type -a shows all", 6.0, 0.2, "1.0", 0.48, "green"), T("a dot in PATH = this folder", 6.0, -1.0, "1.1", 0.4, "red")]),
  "I tried it on my own test machine. I made a small harmless script with the name L S, and put my folder |at the front of the list. Then I typed L S. |And my fake one started! The real one is still there, but nobody asks it any more.",
  ("How do you see that? |Type, minus A, shows all programs with this name, in the right order. That's your detective tool. |And never put a dot into PATH. It means, the folder where I am now. Then anybody could leave a fake L S in a shared folder, and wait for you.", "Something strange? type -a name"))
L.scene("rc", "Make it stay", dict(type="stage", acc="violet", items=[
    B("terminal closed", -5.2, 3.0, "0", (5.6, 1.3, 0.9), "steel", sub="everything forgotten"), B("~/.bashrc", 1.6, 3.0, "0.1", (5.0, 1.3, 0.9), "violet", mono=True, sub="read by every new shell", hot=["0.1"]), T('export PATH="$PATH:$HOME/bin"', 0, 1.0, "0.2", 0.65, "green", mono=True), T("the old list first, then your folder at the end", 0, 0.1, "0.2", 0.45, "soft", d=14), B("source ~/.bashrc", 0, -1.5, "1.0", (8.0, 1.2, 0.9), "blue", mono=True, sub="read it now", hot=["1.0"])]),
  "When you close the terminal, all of this is forgotten. If you want to keep it, |write it into this hidden file in your home. Every new shell reads it when it starts. |And here's the good way to add a folder. The old list first, and yours at the end. So it can't push itself in front of the system.",
  ("Don't forget the old PATH in this line. Otherwise, no command is found any more. |With source, the shell reads the file again, without closing the window.", "Your own folder goes to the end"))

L.scene("app1", "Real application 1: one program, two worlds", dict(type="stage", acc="blue", items=[
    B("shop program", 0, 3.0, "0", (5.4, 1.4, 0.9), "violet", sub="exactly the same"), W([[-1.6, 2.2, 0], [-3.0, 1.8, 0.1], [-4.4, 1.4, 0]], "0.1", "blue"), W([[1.6, 2.2, 0], [3.0, 1.8, 0.1], [4.4, 1.4, 0]], "0.2", "green"), B("test", -4.8, 0.6, "0.1", (6.4, 1.4, 0.9), "blue", sub="DATABASE=test-db", hot=["0.1"]), B("real life", 4.8, 0.6, "0.2", (6.4, 1.4, 0.9), "green", sub="DATABASE=shop-db", hot=["0.2"]), T("docker run -e NAME=value", 0, -1.3, "1.0", 0.6, "amber", mono=True)]),
  "Application one. A shop has the same program two times. |Once for tests, with invented customers. |And once for real life. How does the program know where it is? It isn't written in the code. It reads it from the environment.",
  ("So nobody has to change the program. It starts with other variables, and works with another database. |In Docker, you give them with minus E. You'll see this in nearly every project.", "The program stays, the environment changes"))
L.scene("app2", "Real application 2: the stolen environment", dict(type="stage", acc="red", items=[
    B("Codecov, 2021", -5.4, 3.2, "0", (5.6, 1.1, 0.9), "violet"), B("script from the internet", -4.0, 1.5, "0.1", (7.0, 1.3, 0.9), "red", sub="one line secretly added", hot=["0.1"]), W([[-0.3, 1.5, 0], [0.7, 1.7, 0.1], [1.7, 1.5, 0]], "0.2", "red"), B("keys, tokens", 4.6, 1.5, "0.2", (5.4, 1.3, 0.9), "amber", sub="from the environment", hot=["0.2"]), T("Jan 31  to  April 1", 4.6, 3.2, "0.3", 0.55, "red"), T("one customer compared the checksum", 0, -0.5, "1.0", 0.6, "green"), T("keys: only where needed, and easy to change", 0, -1.8, "1.1", 0.48, "amber")]),
  "Application two. The environment is handy for passwords and keys, too. And that's why thieves look there. In twenty twenty one, somebody secretly changed |a small script of the company Codecov. Many programmers ran it in their build machines. |The new line sent the whole environment to the attacker, with all the keys in it. |For two months, nobody noticed.",
  ("And how was it found? |One careful customer compared the checksum of the script, and it was wrong. So check what you download. |And give a program only the keys that it really needs. Whatever is in the environment, every child can read.", "Every child sees the whole environment"))
L.scene("app3", "Real application 3: sudo doesn't trust you", dict(type="stage", acc="green", items=[
    B("your PATH", -4.8, 2.9, "0", (6.4, 1.3, 0.9), "red", sub="perhaps with a fake folder"), B("sudo", 1.0, 2.9, "0.1", (3.4, 1.3, 0.9), "violet", mono=True), dict(k="block", t="", pos=[-1.0, 2.6, 0.3], size=[0.25, 2.4, 1.8], color="green", glass=True, at="0.1"), B("secure_path", 6.0, 2.9, "0.2", (5.0, 1.3, 0.9), "green", mono=True, sub="its own fixed list", hot=["0.2"]), T("the environment: thrown away, start fresh", 0, 0.9, "0.3", 0.55, "green"), T("in scripts for root:  /usr/bin/tar, not tar", 0, -1.0, "1.0", 0.55, "amber")]),
  "Application three. Imagine, an attacker has put a fake folder into your list. Now you type sudo, and a command. Would the fake one start with the rights of root? |Sudo knows this trick. |On systems like Ubuntu, it brings its own fixed list of folders. |And it throws away most of your environment.",
  ("The same idea is important for you. |If you write a script that runs as root, write the full way to every program. Then nobody can put another one in between. Attacks on PATH are old, but they still work where somebody forgets this.", "Root scripts: always the full path"))

L.doubts(
  ("My own script: command not found", [B("$ hello.sh", -4.6, 2.6, "0", (5.6, 1.4, 0.9), "red", mono=True, sub="command not found"), B("$ ./hello.sh", 4.6, 2.6, "0.1", (5.8, 1.4, 0.9), "green", mono=True, sub="this folder, this file", hot=["0.1"]), T("this folder is not in the list. good so!", 0, 0.4, "0.2", 0.55, "amber")], "red",
    ("My script is in this folder, but the shell says, command not found! |Write a dot and a slash in front. That means, exactly this file, here. |This folder isn't in the list, and now you know why that's good.", "")),
  ("I have destroyed my PATH!", [B("PATH=/my/folder", 0, 3.0, "0", (8.0, 1.2, 0.9), "red", mono=True), T("ls: command not found", 0, 1.8, "0", 0.5, "red", mono=True, d=12), T("1  open a new terminal", -4.6, 0.4, "0.1", 0.5, "green"), T("2  /usr/bin/nano ~/.bashrc", 4.2, 0.4, "0.2", 0.5, "green", mono=True)], "amber",
    ("I've written over my PATH, and nothing works any more! Don't worry. |Open a new terminal. If it was only typed, it's gone. |If it's in the file, start the editor with its full way, and repair it.", "")),
  ("Single or double quotes?", [B('echo "$name"', -4.6, 2.6, "0.1", (6.4, 1.4, 0.9), "green", mono=True, sub="asha"), B("echo '$name'", 4.6, 2.6, "0.2", (6.4, 1.4, 0.9), "blue", mono=True, sub="$name", hot=["0.2"]), T('files:  "$file"  because of spaces', 0, 0.4, "0.3", 0.6, "amber")], "blue",
    ("Single or double quotation marks? |In double ones, the shell puts in the value. |In single ones, everything stays as it is. |And always put double ones around a file name. If there's a space in it, it stays one name.", "")),
  ("Which variables are already there?", [lap([cmd("env", "0.1", p="$"), line("HOME=/home/asha", "0.1", d=12, color="green"), line("USER=asha", "0.1", d=18, color="green"), line("SHELL=/bin/bash", "0.1", d=24, color="green"), line("LANG=en_US.UTF-8", "0.1", d=30, color="green")], x=-2.6, s=1.2, fs=52), T("names in capitals: a habit", 6.0, 1.8, "0.2", 0.42, "soft")], "green",
    ("Which variables are there already? |E N V shows them all. Your home, your name, your shell, your language. |Capital letters are a habit for the ones that are exported. Your own ones in a script can be small.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("name = asha", 0, 2.8, "0", 0.9, mono=True, until="1.0"), T("what is wrong?", 0, 1.6, "0", 0.55, "soft", until="1.0", d=10), T("the spaces", 0, 0.0, "0.1", 0.95, "red", until="1.0"),
    T("python in two folders of PATH", 0, 2.8, "1", 0.7, until="2.0"), B("$ type -a python3", 0, 0.8, "1.1", (9.6, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    T("PATH=.:/usr/bin:/bin", 0, 2.8, "2", 0.85, mono=True), T("dangerous: the dot", 0, 0.8, "2.1", 0.9, "red")]),
  "Your turn. Question one. What's wrong with this line? |The spaces. The shell thinks that name is a command.",
  "Question two. Python is in two folders of your list. Which one starts? |Ask type, minus A. The first line is the winner.",
  "Question three. What's dangerous in this PATH? |The dot at the front. In a strange folder, a fake program could start, before the real one is asked.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="a=1", color="blue", at="0.1", lines=["a box with", "a label"]), dict(big="export", color="green", at="0.2", lines=["children get", "a copy"]), dict(big="PATH", color="amber", at="0.3", lines=["left to right,", "first one wins"]), dict(big="type -a", color="red", at="0.4", lines=["which one is", "it really?"])]),
  "Let us put it together. |A variable is a box with a label. |With export, the children get a copy. |PATH is the list of folders, and the first hit wins. |And type, minus A, tells you which one it really is.",
  "Now look at your own list. Echo, dollar, PATH. Do you know every folder in it?")
L.scene("end", "", dict(type="end", next="Users, groups and /etc/passwd"),
  "Until now, you were alone on your computer. But Linux was made for many people at the same time. Who are they? And why are there thirty users on a machine that only you use? That's the next video. See you there.")
L.save()
