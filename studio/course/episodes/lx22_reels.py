"""Reels for Linux 22, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "PATH variable"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx22_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 22, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Which ls really starts?", "The shell searches the folders of PATH from left to right, and the first hit wins.", "Two programs named ls. Which one starts?")
L.scene("a", "Which one starts?", dict(type="stage", acc="amber", items=[T("PATH", 0, 4.4, "0.1", 0.7, "amber", mono=True), *[B(t, 0, 3.0 - i * 1.7, a, (7.6, 1.35, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("/usr/local/bin", "ls? no", "0.1", "steel"), ("/usr/bin", "ls? yes, start it", "0.2", "green"), ("/bin", "not asked any more", "1.0", "steel")])], T("the first one wins", 0, -2.2, "1.0", 0.75, "green"), T("echo $PATH", 0, -3.6, "1.1", 0.7, mono=True)]),
  "There can be two programs with the name L S on one computer. Which one starts? The shell has a list of folders, called PATH. |It goes from left to right. In the first one, no L S. |In the second one, yes! It starts this one.",
  "|And it doesn't look any further. The first one wins. |With echo, dollar, PATH, you see your own list. Do you know every folder in it?")
END(L, "From left to right, the first hit wins.", "The first one", "wins")

L = reel(2, "The fake ls", "A folder in front of PATH can hide the real program. type -a shows it.", "This ls is fake. Can you see it?")
L.scene("a", "How do you see it?", dict(type="stage", acc="red", items=[B("PATH=~/test:$PATH", 0, 3.8, "0.1", (8.4, 1.2, 0.8), "steel", mono=True, h=0.6), B("ls", 0, 2.1, "0.2", (6.4, 1.3, 0.8), "red", mono=True, sub="my fake one starts", hot=["0.2"]), B("type -a ls", 0, 0.0, "1.0", (7.6, 1.2, 0.8), "green", mono=True, hot=["1.0"]), T("1  ~/test/ls", 0, -1.5, "1.1", 0.65, "red", mono=True), T("2  /usr/bin/ls", 0, -2.5, "1.1", 0.65, "green", mono=True, d=10), T("never put a dot in PATH", 0, -3.9, "1.2", 0.55, "amber")]),
  "On my own test machine, I made a harmless fake L S, and put its folder |at the front of the PATH. I typed L S, and |the fake one started! How do you see something like this?",
  "|Type, minus A, and the name. |It shows all programs with this name. The first line is the one that starts. |And never put a dot into your PATH, or a strange folder can do this to you.")
END(L, "A command acts strange? Ask type, minus A.", "Strange?", "type -a")

L = reel(3, "What 'command not found' really means", "Not found means: not in the folders of PATH.", "The program is there. Linux says: not found")
L.scene("a", "Why is it not found?", dict(type="stage", acc="blue", items=[B("hello.sh", 0, 3.7, "0", (7.4, 1.3, 0.8), "blue", mono=True, sub="is in this folder"), T("command not found", 0, 2.2, "0.1", 0.7, "red", mono=True), T("the shell only looks in PATH", 0, 0.6, "1.0", 0.56, "amber"), T("this folder is not in it", 0, -0.4, "1.1", 0.56), B("./hello.sh", 0, -2.2, "1.2", (7.4, 1.4, 0.8), "green", mono=True, sub="exactly this file, here", hot=["1.2"])]),
  "Your script is here, you can see it. You type its name, and Linux says, |command not found. Why?",
  "The shell doesn't look around. |It only looks into the folders of the list PATH. |And the folder where you are isn't one of them. That's for your safety. |Write dot, slash, in front. That means, exactly this file, here.")
END(L, "Not found means, not in my list.", "Not found =", "not in PATH")

L = reel(4, "One space, and it breaks", "name = asha is a command with two arguments, name=asha is a variable.", "This one space breaks every beginner script")
L.scene("a", "What is wrong?", dict(type="stage", acc="violet", items=[B("name = asha", 0, 3.6, "0", (7.8, 1.3, 0.8), "red", mono=True), T("name: command not found", 0, 2.2, "0.1", 0.5, "red", mono=True), *[B(t, x, 0.4, "1.0", (w, 1.1, 0.8), c, mono=True, d=i * 8) for i, (t, x, w, c) in enumerate([("name", -2.7, 2.8, "amber"), ("=", 0, 1.8, "steel"), ("asha", 2.7, 2.8, "steel")])], T("a command, and two words", 0, -0.8, "1.0", 0.55, "amber", d=24), B("name=asha", 0, -2.7, "1.1", (7.8, 1.3, 0.8), "green", mono=True, hot=["1.1"])]),
  "You want to put your name into a variable. In other languages, this is right. But the shell says, |command not found. What's wrong?",
  "The shell cuts every line at the spaces. |So it sees a command called name, and two words behind it. |Take the spaces away, and it's a variable.")
END(L, "In the shell, no space around the equals sign.", "name=value,", "no spaces")

L = reel(5, "The keys that flew away for two months", "Codecov 2021: a changed script sent the environment of build machines away. A checksum exposed it.", "One hidden line stole keys for two months")
L.scene("a", "How was it found?", dict(type="stage", acc="red", items=[B("Codecov, 2021", 0, 4.0, "0", (7.4, 1.1, 0.8), "violet"), B("script", 0, 2.3, "0.1", (7.4, 1.3, 0.8), "red", sub="one line secretly added", hot=["0.1"]), W(0, 1.6, 0.9, "0.2", "red"), B("all variables", 0, 0.2, "0.2", (7.4, 1.3, 0.8), "amber", sub="with keys and tokens"), B("sha256sum", 0, -2.0, "1.0", (7.4, 1.3, 0.8), "green", mono=True, sub="one customer checked it", hot=["1.0"]), T("not the same!", 0, -3.4, "1.1", 0.75, "red")]),
  "Twenty twenty one. Many programmers use a small script of the company Codecov. |Somebody secretly adds one line to it. |It sends all environment variables away, with keys and tokens in them. For two months, nobody sees it. How was it found?",
  "|One careful customer calculated the checksum of the script, |and it wasn't the same as the official one. That's all. So check what you download, and give a program only the keys that it needs.")
END(L, "One checksum found what two months had hidden.", "Check the", "checksum")

L = reel(6, "Why sudo ignores your PATH", "sudo uses its own secure_path, so a fake program cannot run as root.", "sudo does not trust you. Good!")
L.scene("a", "Why does it do that?", dict(type="stage", acc="green", items=[B("your PATH", 0, 3.8, "0", (7.4, 1.3, 0.8), "red", sub="a fake folder in front?"), dict(k="block", t="", pos=[0, 2.4, 0.2], size=[7.4, 0.2, 1.4], color="green", glass=True, at="1.0"), B("sudo", 0, 1.0, "0.1", (7.4, 1.3, 0.8), "violet", mono=True, sub="rights of root"), B("secure_path", 0, -1.0, "1.1", (7.4, 1.3, 0.8), "green", mono=True, sub="its own fixed list", hot=["1.1"]), T("your script for root:", 0, -2.8, "1.2", 0.55, "amber"), T("/usr/bin/tar, not tar", 0, -3.7, "1.2", 0.6, "green", mono=True)]),
  "Your list of folders, PATH, decides which program starts. What if there's a fake one in front, |and you type sudo? Would the fake program get the rights of root?",
  "No. |Sudo throws your list away. |On systems like Ubuntu, it brings its own, with only the folders of the system. |Do the same in your scripts for root. Always write the full way to the program.")
END(L, "For root, always the full path.", "For root:", "the full path")
