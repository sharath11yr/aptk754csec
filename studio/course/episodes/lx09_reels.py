"""Reels for Linux 09, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "mkdir command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx09_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 9, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "An empty file restarts a server", "On Ubuntu, the file /run/reboot-required tells people and tools that a restart is needed.", "This tiny file restarts a whole server")
L.scene("a", "How can a file do that?", dict(type="stage", acc="amber", items=[B("a new kernel", 0, 3.6, "0", (7.0, 1.2, 0.8), "green"), W(0, 2.9, 2.2, "0.1", "green"), B("/run/reboot-required", 0, 1.4, "0.1", (8.4, 1.4, 0.8), "amber", mono=True, h=0.55, hot=["0.1", "1.0"]), W(0, 0.6, -0.1, "0.2", "blue"), B("file there?  restart", 0, -0.9, "0.2", (7.6, 1.3, 0.8), "blue", hot=["0.2"]), T("/run is in the memory", 0, -2.6, "1.0", 0.6, "violet"), T("gone after the restart", 0, -3.7, "1.1", 0.65, "green")]),
  "An Ubuntu server gets a new kernel. The old one is still running, so the update |leaves a small file. Reboot required. At night, a tool asks only one thing. |Is this file there? Then restart.",
  "And who deletes it? Nobody. |This folder lives in the memory. |After the restart, the file is gone by itself.")
END(L, "Sometimes a file says everything just by being there.", "It exists.", "That is the message")

L = reel(2, "Why is it called touch?", "touch sets the time of a file to now. If there is no such file, it makes an empty one.", "Why is this command called touch?")
L.scene("a", "Why this name?", dict(type="stage", acc="green", items=[B("notes.txt", 0, 3.4, "0", (6.4, 1.4, 0.8), "blue", mono=True, hot=["0.1"]), G("Dec 20 09:14", 0, 1.8, "0", "steel", s=1.3, mono=True, until="0.1"), G("Dec 23 21:53", 0, 1.8, "0.1", "green", s=1.3, mono=True), T("the text stays the same", 0, 0.4, "0.2", 0.6, "soft"), B("new.txt", 0, -1.4, "1.1", (6.4, 1.4, 0.8), "green", mono=True, hot=["1.1"]), T("0 bytes", 0, -3.0, "1.1", 0.9, "amber", d=12)]),
  "Every file remembers its last change. When you touch it, |the time becomes now. |The text stays the same, as if you only put your finger on it.",
  "And if there's no file with this name? |Then touch makes one. Empty, zero bytes. That's what most people use it for.")
END(L, "Touch means, set the time to now. The new file is only a side effect.", "touch = now", "or a new file")

L = reel(3, "What does mkdir really write?", "A new folder is one new line in the list of its parent, with two entries inside: . and ..", "What does Linux write when you make a folder?")
L.scene("a", "What is written?", dict(type="stage", acc="blue", items=[B("list of /home/asha", 0, 4.0, "0", (7.6, 1.0, 0.8), "amber"), *[B(n, 0, 2.7 - i * 1.25, "0", (6.0, 1.0, 0.7), "steel", mono=True, d=i * 5) for i, n in enumerate(["notes", "photos"])], B("shop", 0, 0.2, "0.1", (6.0, 1.0, 0.7), "green", mono=True, hot=["0.1"]), W(0, -0.4, -1.3, "1.0", "green"), B(".", -2.1, -2.1, "1.0", (3.8, 1.5, 0.8), "amber", mono=True, h=0.9, sub="itself", hot=["1.0"]), B("..", 2.1, -2.1, "1.1", (3.8, 1.5, 0.8), "blue", mono=True, h=0.9, sub="its parent", hot=["1.1"]), T("so  cd ..  finds the way", 0, -3.8, "1.2", 0.62, "green")]),
  "You type, M K DIR, shop. What does Linux write on the disk? |One new line, in the list of the parent folder. That's all you see from outside.",
  "But inside there are already two names. |One dot, the folder itself. |Two dots, its parent. |That's how C D, two dots, finds the way back.")
END(L, "A folder is born with a way home.", "A new line,", "and a way home")

L = reel(4, "The file that lies about its age", "touch can set an old time. stat shows the change time, which the kernel writes.", "This file lies about its age")
L.scene("a", "How do you catch it?", dict(type="stage", acc="violet", items=[B("login.php", 0, 3.6, "0", (7.0, 1.3, 0.8), "red", mono=True, sub="changed last night"), B("Modify  2020-01-01", 0, 1.5, "0.1", (8.4, 1.3, 0.8), "amber", mono=True, h=0.55, hot=["0.1"]), T("looks old and boring", 0, 0.2, "0.2", 0.6, "amber"), B("Change  2026-12-23", 0, -1.4, "1.1", (8.4, 1.3, 0.8), "green", mono=True, h=0.55, hot=["1.1"]), T("written by the kernel", 0, -2.7, "1.1", 0.6, "green", d=12), T("$ stat login.php", 0, -4.0, "1.0", 0.6, mono=True)]),
  "An attacker changed a file on a server last night. Then he gave it |a time from years ago. |Now it looks old, and nobody checks it. How do you catch it?",
  "|Type stat, and the name. There's a second time. |The change time is written by the kernel itself, at the moment when the first one was set. The two don't match.")
END(L, "One time can be set by hand. Compare it with the other one.", "Compare", "both times")

L = reel(5, "Three folders in one line", "mkdir -p makes every missing folder of a path.", "Three folders with one command")
L.scene("a", "How do you do it in one line?", dict(type="stage", acc="blue", items=[B("mkdir 2026/12/photos", 0, 3.8, "0", (8.6, 1.2, 0.8), "red", mono=True, h=0.55, until="1.0"), T("No such file or directory", 0, 2.4, "0.1", 0.6, "red", until="1.0"), B("mkdir -p 2026/12/photos", 0, 3.8, "1.0", (8.6, 1.2, 0.8), "green", mono=True, h=0.5, hot=["1.0"]), *[B(n, -1.6 + i * 1.6, 1.2 - i * 1.6, "1.1", (4.4, 1.2, 0.8), "blue", mono=True, d=i * 14) for i, n in enumerate(["2026", "12", "photos"])], T("p = parents", 0, -3.8, "1.2", 0.8, "amber")]),
  "Year, month, photos. Three folders, one in the other. You type it in one line, and |Linux refuses. The folder twelve doesn't exist yet, so nothing can be written into it.",
  "|Add minus p. |Now it walks along the path, and makes every folder that's missing. |P stands for parents. WordPress does the same for your photos, every month.")
END(L, "Minus p makes the whole path, and never complains.", "The whole path:", "mkdir -p")

L = reel(6, "Empty, but not empty?", "rmdir refuses because of a hidden file. ls -a shows it.", "Linux says: not empty. But I see nothing")
L.scene("a", "What is still in there?", dict(type="stage", acc="red", items=[lap([cmd("ls shop", "0"), out("", "0"), cmd("rmdir shop", "0.1"), out("Directory not empty", "0.2", "#ff6b6b"), cmd("ls -a shop", "1.0"), out(".  ..  .config", "1.1", "#4fd6a8")], y=0.0, s=1.04, fs=60), T("rmdir never deletes your work", 0, -2.8, "1.2", 0.55, "green")]),
  "L S shows nothing in this folder. So you want to remove it. |RM DIR, shop. And Linux says, |directory not empty. Who's right?",
  "|Look with minus a. |A hidden file! Its name starts with a dot. Be happy that this command is so careful. |It only removes what's really empty.")
END(L, "Not empty means, look again.", "Not empty?", "ls -a")
