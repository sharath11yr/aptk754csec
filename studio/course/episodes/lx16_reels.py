"""Reels for Linux 16, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "man pages"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx16_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 16, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Same command, another system: disaster", "killall stops programs by name on Linux, and nearly everything on Solaris.", "Same command. One system survives, one does not")
L.scene("a", "What is the difference?", dict(type="stage", acc="red", items=[B("killall editor", 0, 4.0, "0", (7.8, 1.2, 0.8), "steel", mono=True), B("Linux", 0, 2.2, "0.1", (7.4, 1.3, 0.8), "green", sub="stops programs named editor", hot=["0.1"]), B("Solaris", 0, 0.4, "0.2", (7.4, 1.3, 0.8), "red", sub="stops nearly everything", hot=["0.2"]), T("made for the shutdown", 0, -1.2, "1.0", 0.6, "amber"), B("man killall", 0, -3.0, "1.1", (7.4, 1.3, 0.8), "blue", mono=True, sub="the warning is written there", hot=["1.1"])]),
  "The same command on two systems. |On Linux, it stops all programs with the name editor. |On Solaris, it stops nearly everything. The whole machine goes down. Why?",
  "|There, it was made for the moment when the machine shuts down. |The Linux manual page even warns you about it. So on a new system, read its own manual first.")
END(L, "The same name doesn't mean the same command.", "New system?", "Read its manual")

L = reel(2, "Never paste this", "Fake robot checks ask you to paste a command into your terminal. Microsoft calls it ClickFix.", "This 'robot check' hacks you")
L.scene("a", "What is wrong here?", dict(type="stage", acc="violet", items=[B("I am not a robot", 0, 3.8, "0", (7.8, 1.3, 0.8), "blue", sub="paste this into your terminal"), B("curl ... | bash", 0, 2.0, "0.1", (7.8, 1.3, 0.8), "red", mono=True, hot=["0.1"]), T("gets something, unknown", 0, 0.5, "1.0", 0.58, "amber"), T("and starts it at once", 0, -0.7, "1.1", 0.58, "red"), T("a real check never needs", 0, -2.5, "1.2", 0.58, "green"), T("your terminal", 0, -3.4, "1.2", 0.58, "green")]),
  "A website says, prove that you're not a robot. |Copy this line, paste it into your terminal, press enter. What's wrong here?",
  "|The first word gets something from the internet. |The second one starts it at once, before anybody has read it. You'd attack yourself. |No real check ever needs your terminal. Close the page.")
END(L, "Never paste a command that you can't explain.", "Can't explain it?", "Don't paste it")

L = reel(3, "Read any usage line", "Square brackets mean optional, three dots mean one or many, a word in capitals is yours.", "This line looks like a secret code")
L.scene("a", "How do you read it?", dict(type="stage", acc="amber", items=[B("cp [OPTION]... SOURCE DEST", 0, 3.8, "0", (8.8, 1.3, 0.8), "steel", mono=True, h=0.5), *[B(t, 0, 2.0 - i * 1.6, a, (7.4, 1.3, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("[  ]", "you may, or not", "0.1", "blue"), ("...", "one, or many", "0.2", "violet"), ("SOURCE", "a must: put your word", "0.3", "red")])], B("cp -p a.txt backup/", 0, -3.4, "1.0", (8.0, 1.3, 0.8), "green", mono=True, h=0.6, hot=["1.0"])]),
  "Every help page starts with a line like this. How do you read it? |Square brackets. You may write it, or not. |Three dots. One, or many. |A word in capital letters without brackets is a must. You put your own word there.",
  "|So this is a correct sentence. An option, what to copy, and where. Three rules, and you can read the help of every command.")
END(L, "Brackets, may. Dots, many. Capital word, yours.", "[ ] = may", "... = many")

L = reel(4, "Find a command without its name", "man -k searches the first line of all manual pages.", "Forgot the name of the command? Do this")
L.scene("a", "How do you search for it?", dict(type="stage", acc="blue", items=[T("how full is my disk?", 0, 4.3, "0", 0.7, "amber"), lap([cmd('man -k "disk space"', "0.1"), out("df (1) - report disk", "0.2", "#4fd6a8"), out("  space usage", "0.2", "#4fd6a8")], y=-0.35, s=0.9, fs=62), B("man df", 0, -3.2, "1.0", (7.4, 1.3, 0.8), "green", mono=True, sub="now read how it works", hot=["1.0"])]),
  "You want to know how full your disk is, but you don't know the command. What now? |Man, minus K, and your word. K for keyword. |Linux searches all manual pages, and there it is. D F.",
  "|Then you open this page, and read how it works. From a question to the right command, without the internet.")
END(L, "You don't need to know the name. You need to know how to ask.", "Don't know it?", "man -k")

L = reel(5, "The tutorial was right. In the past", "The manual on your machine fits your version. Old tutorials may not.", "Why does the tutorial not work for you?")
L.scene("a", "Who is right?", dict(type="stage", acc="green", items=[B("tutorial: cp -n", 0, 3.8, "0", (7.8, 1.3, 0.8), "steel", mono=True, sub="old version"), B("your machine", 0, 2.0, "0.1", (7.8, 1.3, 0.8), "blue", sub="new version"), T("warning: behavior of -n", 0, 0.5, "0.2", 0.48, "amber", mono=True), T("may change in future", 0, -0.3, "0.2", 0.48, "amber", mono=True, d=8), B("man cp", 0, -2.2, "1.0", (7.8, 1.4, 0.8), "green", mono=True, sub="installed together with cp", hot=["1.0"]), T("fits exactly", 0, -3.8, "1.1", 0.75, "green")]),
  "You copy a command from a tutorial. It was right, when it was written. But |your machine has a newer version, and |suddenly there's a warning. Who's right?",
  "|The manual on your own machine. It was installed together with the command. |So it fits exactly to your version. The internet and an A I can only guess it.")
END(L, "Take the idea from the internet. Take the truth from the manual.", "Idea: internet", "Truth: man")

L = reel(6, "Why is there a (5) behind the name?", "man pages have sections: 1 for commands, 5 for files, 8 for administrators.", "What does passwd(5) mean?")
L.scene("a", "Why a number?", dict(type="stage", acc="violet", items=[B("passwd(1)", 0, 3.6, "0.1", (7.4, 1.4, 0.8), "green", mono=True, sub="the command: change it", hot=["0.1"]), B("passwd(5)", 0, 1.7, "0.2", (7.4, 1.4, 0.8), "amber", mono=True, sub="the file: what is in it", hot=["0.2"]), B("man 5 passwd", 0, -0.6, "1.0", (7.4, 1.3, 0.8), "steel", mono=True, hot=["1.0"]), *[T(t, 0, -2.2 - i * 0.9, "1.1", 0.58, c, d=i * 14) for i, (t, c) in enumerate([("1  commands", "green"), ("5  files", "amber"), ("8  for administrators", "violet")])]]),
  "Why is there a number behind the names in Linux books? Because one name can have two pages. |With a one, it's the command that changes your password. |With a five, it's the file, and what's written in it.",
  "|Put the number in between, and you get the right page. |One for commands, five for files, eight for administrators.")
END(L, "One, commands. Five, files. Eight, administrators.", "1 = command", "5 = file")
