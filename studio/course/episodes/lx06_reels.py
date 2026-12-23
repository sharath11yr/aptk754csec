"""Reels for Linux 06, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux folders"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx06_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 6, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Where is the C drive in Linux?", "Linux has no drive letters. There is one tree, and every disk becomes a folder in it.", "Linux has no C drive. So where are your files?")
L.scene("a", "Where is the C drive?", dict(type="stage", acc="amber", items=[*[B(t, 0, 3.2 - i * 2.3, "0", (5.0, 1.7, 1.0), "blue", sub=u, until="1.0", d=i * 5) for i, (t, u) in enumerate([("C:", "Windows"), ("D:", "data"), ("E:", "USB stick")])],
    B("/", 0, 3.6, "1.0", (2.6, 1.6, 0.9), "amber", h=1.2, hot=["1.0"]), P([[0, 2.8, 0], [-1.6, 2.2, 0.1], [-2.3, 1.6, 0]], "1.1", "amber"), P([[0, 2.8, 0], [1.6, 2.2, 0.1], [2.3, 1.6, 0]], "1.1", "amber"), B("/home", -2.3, 0.9, "1.1", (3.9, 1.3, 0.8), "blue", mono=True), B("/media", 2.3, 0.9, "1.1", (3.9, 1.3, 0.8), "steel", mono=True), P([[2.3, 0.2, 0], [2.4, -0.4, 0.1], [2.3, -1.0, 0]], "1.2", "green"), B("USB stick", 2.3, -1.7, "1.2", (3.9, 1.3, 0.8), "green", hot=["1.2"])]),
  "In Windows, every disk has a letter. C, D, E. In Linux, you look for the C drive, and you find nothing. Where did it go?",
  "In Linux there's only |one root, a single slash. |Everything grows from it, like a tree. And your stick? |It becomes a new branch. One more folder.")
END(L, "One tree. Every disk is only a folder in it.", "No letters.", "One tree.")

L = reel(2, "What does a factory reset delete?", "Android keeps the system and your data in two places. A factory reset clears only /data.", "Factory reset: what is really deleted?")
L.scene("a", "What is really deleted?", dict(type="stage", acc="blue", items=[dict(k="phone", pos=[0, 1.0, 0], rot=[0, 0.2, 0], s=1.35, at="0", until="0.1"), B("/system", 0, 2.8, "0.1", (6.8, 1.9, 0.9), "green", mono=True, sub="Android itself", hot=["0.1", "1.1"]), B("/data", 0, 0.2, "0.2", (6.8, 1.9, 0.9), "blue", mono=True, sub="apps, chats, photos", hot=["0.2"], until="1.0"), B("/data", 0, 0.2, "1.0", (6.8, 1.9, 0.9), "red", mono=True, sub="empty", hot=["1.0"]), T("deleted", 0, -1.6, "1.0", 0.85, "red"), T("Android stays", 0, 4.4, "1.1", 0.6, "green")]),
  "You sell your phone, and press factory reset. After a few minutes, it's like new. But why is Android still there? Because there are two rooms. In |system lives Android. In |data live your apps, chats and photos.",
  "|The reset empties only the second room. |The system was never touched. So nobody has to install it again.")
END(L, "Make a backup first. What was in data, is gone.", "System stays.", "Your data goes.")

L = reel(3, "The file that isn't there", "Files in /proc are not on any disk. The kernel writes the answer in the moment you read.", "This Linux file is on no disk. And you can read it")
L.scene("a", "A file on no disk?", dict(type="stage", acc="green", items=[lap([cmd("cat /proc/uptime", "0.1"), out("4312.55 16802.10", "0.2", "#4fd6a8", hl="0.2")], y=0.0, s=1.04, fs=58, title="example"), T("running for 4312 seconds", 0, -2.8, "0.3", 0.66, "green")]),
  "This file is on no disk. Its size is zero. And still, |if you read it, |there is an answer in it. How long has this machine been running? |Four thousand three hundred seconds.")
L.scene("b", "Who wrote that?", dict(type="stage", acc="amber", items=[B("you read", 0, 3.4, "0", (6.2, 1.4, 0.8), "blue"), P([[-1.2, 2.6, 0.1], [-1.5, 1.8, 0.3], [-1.2, 1.0, 0.1]], "0.1", "blue"), B("kernel", 0, 0.3, "0.1", (6.2, 1.4, 0.8), "amber", hot=["0.1"]), P([[1.2, 1.0, 0.1], [1.5, 1.8, 0.3], [1.2, 2.6, 0.1]], "0.2", "green"), T("the answer, made just now", 0, -1.4, "0.2", 0.65, "green")]),
  "Who wrote that? In the moment you read it, |the kernel gets the question, and |writes the answer for you. Fresh, every time.")
END(L, "The folder proc is a window into the running kernel.", "/proc is a window", "into the kernel")

L = reel(4, "Why did the website stop?", "A growing log file can fill the disk and stop a server. A separate place for /var/log stops this.", "One diary stopped the whole website")
L.scene("a", "Why did it stop?", dict(type="stage", acc="violet", items=[B("", 0, 2.0, "0", (8.0, 1.8, 0.7), "steel", until="1.0"), *[dict(k="block", t="", pos=[-3.45 + i * 0.86, 2.0, 0.5], size=[0.78, 1.35, 0.5], color="violet", at="0.1", d=i * 7, until="1.0", fill="#6a55b8" if i < 7 else "#c2424d") for i in range(9)], T("/var/log", 0, 3.7, "0", 0.75, "violet", mono=True, until="1.0"), T("disk full", 0, 0.1, "0.2", 1.0, "red", until="1.0"), T("website stops", 0, -1.4, "0.2", 0.8, "red", until="1.0", d=8),
    B("website", 0, 3.0, "1.0", (7.0, 1.7, 0.9), "green", hot=["1.1"]), dict(k="block", t="", pos=[0, 1.4, 0], size=[8.0, 0.22, 1.8], color="amber", at="1.0", hot=["1.0"]), B("/var/log", 0, -0.2, "1.0", (7.0, 1.7, 0.9), "violet", mono=True, sub="own space, own limit"), T("the website lives", 0, -2.2, "1.1", 0.8, "green")]),
  "A server writes a diary, the log. One program has an error, and writes about it. |Again, and again, and again. The diary grows, until |the disk is full. And now the website can't save anything. It stops.",
  "The solution is simple. |Give the diary its own space, with a wall. If it's full, only the diary is full. |The website goes on.")
END(L, "What can grow without end, needs its own room.", "What grows needs", "its own room")

L = reel(5, "Why do defenders look in /tmp?", "Everybody may write in /tmp. A program that starts from there is a strong warning sign.", "Why do defenders always look in this folder?")
L.scene("a", "Why this folder?", dict(type="stage", acc="red", items=[B("/usr/bin", 0, 3.0, "0", (7.0, 1.8, 0.9), "green", mono=True, sub="programs: only root may write", hot=["0.1"]), B("/tmp", 0, 0.4, "0.2", (7.0, 1.8, 0.9), "red", mono=True, sub="everybody may write", hot=["0.2", "1.0"]), G("unknown program", 0, -1.6, "0.3", "red", s=1.0), T("starts from /tmp?", 0, -3.0, "1.0", 0.75, "amber"), G("ALARM", 0, -4.2, "1.1", "red", s=1.2)]),
  "Somebody got into a server, as a small user. Where can he put his program? |In the folder of the normal programs? No, only root may write there. But |T M P is open for everybody. So strange files |very often lie there.",
  "Normal programs almost never start from T M P. |If one does, |the security tool raises an alarm. And an administrator can forbid it completely.")
END(L, "If you know the normal place of everything, you see what's in the wrong place.", "Know the normal,", "see the strange")

L = reel(6, "How to read a Linux path", "/home/asha/web/index.html: read it like an address, from the big to the small.", "Read any Linux path in 20 seconds")
L.scene("a", "How do you read this?", dict(type="stage", acc="blue", items=[T("/home/asha/web/index.html", 0, 4.6, "0", 0.62, "white", mono=True), *[B(t, 0, 3.0 - i * 1.75, a, (7.0, 1.4, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("/", "the root: start here", "0.1", "amber"), ("home", "where the people live", "0.2", "blue"), ("asha", "the room of Asha", "1.0", "blue"), ("web", "a folder in it", "1.1", "green"), ("index.html", "the file", "1.2", "violet")])]]),
  "How do you read such a long line? Like an address, from the big to the small. |The first slash is the root, the beginning. |Home, there live the people.",
  "|Asha, this is her room. |Web is a folder in it. And at the end, |the file. Finished.")
END(L, "A path is only an address. Read it from left to right.", "From big to small,", "like an address")
