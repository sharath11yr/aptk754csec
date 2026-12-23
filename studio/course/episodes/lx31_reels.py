"""Reels for Linux 31, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "kill command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx31_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 31, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "kill does not kill", "kill sends a message; the program may clean up or ignore it.", "You typed kill. It is still alive!")
L.scene("a", "Why is it still there?", dict(type="stage", acc="amber", items=[row("$ kill 4120", 3.9, "0", "steel", h=0.7), T("signal 15: please finish", 0, 2.6, "0.1", 0.6, "amber"), *[B(t, 0, 1.2 - i * 1.1, "0.2", (7.4, 0.9, 0.8), "green", h=0.46, d=i * 14) for i, t in enumerate(["save the open work", "close the files", "stop"])], T("or: ignore it", 0, -2.4, "1.0", 0.65, "red"), T("wait 10 seconds", 0, -3.8, "1.1", 0.65, "amber")]),
  "You type kill, and the program is still there. Why? |Because kill only sends a message. Please finish. |A good program now saves its work, closes its files, and then it stops. That needs a moment.",
  "|And a program may even ignore the message. |So give it some seconds. Only if nothing happens, there's a stronger way.")
END(L, "Kill is a polite question.", "kill asks,", "it doesn't kill")

L = reel(2, "Why kill -9 is dangerous", "Signal 9 removes a process at once; nothing is saved.", "Stop typing kill -9 first!")
L.scene("a", "What is so bad about it?", dict(type="stage", acc="red", items=[B("kill -9", 0, 3.7, "0", (7.0, 1.4, 0.8), "red", mono=True, h=0.85), T("the program is never asked", 0, 2.2, "0.1", 0.55, "red"), T("half a file on the disk", 0, 0.8, "0.2", 0.58, "amber"), T("a lock left behind", 0, -0.2, "0.2", 0.58, "amber", d=12), row("1.  kill 4120", -1.8, "1.0", "green", w=7.0, h=0.6), T("wait", 0, -2.9, "1.0", 0.5, "soft", d=14), row("2.  kill -9 4120", -3.9, "1.1", "red", w=7.0, h=0.6)]),
  "Many people type kill, minus nine, as their first idea. What's so bad about it? |The program never hears it. The kernel just takes it away. |So nothing is saved. There may be half a file on the disk, and a lock that nobody opens any more.",
  "|First, a normal kill, and some seconds of time. |And only if nothing helps, minus nine. For a database, this difference can cost you a long repair.")
END(L, "Nine is the last idea, not the first.", "First kill,", "then maybe -9")

L = reel(3, "Ctrl Z does not quit", "Ctrl+Z freezes a program; fg brings it back.", "You pressed Ctrl Z. Where is your text?")
L.scene("a", "Is it lost?", dict(type="stage", acc="violet", items=[row("[1]+ Stopped   vim", 3.9, "0", "amber", h=0.62), T("frozen, not finished", 0, 2.6, "0.1", 0.65, "violet"), B("fg", 0, 0.8, "0.2", (6.6, 1.4, 0.8), "green", mono=True, sub="back to the front", hot=["0.2"], h=0.8), B("bg", 0, -1.0, "1.0", (6.6, 1.4, 0.8), "blue", mono=True, sub="go on in the background", h=0.8), B("jobs", 0, -2.8, "1.1", (6.6, 1.4, 0.8), "amber", mono=True, sub="who is sleeping here?", h=0.7)]),
  "You wrote a long text in vim, pressed control Z, and it's gone. Is it lost? |No! Control Z doesn't quit. It freezes the program in the middle of its work. |Type F G, and it's back, with all your text.",
  "|With B G, it goes on in the background. Good for a long copy. |And jobs shows you everything that's sleeping in this terminal. Perhaps you find ten old editors there.")
END(L, "Control C stops, control Z freezes.", "Gone? Type", "fg")

L = reel(4, "What does exit code 137 mean?", "137 = 128 + 9: the process was killed, often by the out-of-memory killer.", "Your container died with 137. Why this number?")
L.scene("a", "What does it tell you?", dict(type="stage", acc="red", items=[T("137", 0, 3.5, "0", 1.8, "red", mono=True), T("= 128 + 9", 0, 1.8, "0.1", 1.0, "amber", mono=True), T("somebody sent signal 9", 0, 0.5, "0.1", 0.58, "soft", d=12), B("memory full", 0, -1.2, "1.0", (7.6, 1.3, 0.8), "red", sub="the kernel chose this process", hot=["1.0"]), B("too slow to stop", 0, -3.0, "1.1", (7.6, 1.3, 0.8), "amber", sub="docker stop waits, then kills")]),
  "A container ends, and all you get is a number, one hundred and thirty seven. What does it tell you? |Take away one hundred twenty eight, and nine is left. Somebody sent signal nine.",
  "Mostly, there are two reasons. |The memory was full, and the kernel had to choose a victim. You find that in the log of the kernel. |Or you stopped it yourself, and the program was too slow to say goodbye. After some seconds, docker sends signal nine.")
END(L, "One hundred twenty eight plus the signal.", "137 = killed", "with signal 9")

L = reel(5, "New settings, and nobody notices", "nginx reads new settings on HUP and lets old workers finish.", "Change a web server with 1000 visitors on it?")
L.scene("a", "How does that work?", dict(type="stage", acc="green", items=[B("nginx", 0, 3.8, "0", (6.0, 1.1, 0.8), "blue", mono=True), T("HUP: read your settings again", 0, 2.6, "0.1", 0.52, "amber"), B("new workers", 0, 1.1, "0.2", (7.6, 1.3, 0.8), "green", sub="take the new visitors", hot=["0.2"]), B("old workers", 0, -0.7, "1.0", (7.6, 1.3, 0.8), "steel", sub="serve their visitors to the end"), T("nobody is thrown out", 0, -2.4, "1.0", 0.62, "green", d=14), T("mistake? the old settings stay", 0, -3.8, "1.1", 0.52, "soft")]),
  "A web server has a thousand visitors, and you change its settings. You don't have to stop it. How does that work? |You send it a signal, H U P. For a server, this means, read your settings again. |It starts new workers, and they take the new visitors.",
  "|The old workers serve their visitors to the end, and then they go. Nobody notices anything. |And if there's a mistake in the new settings, the old ones stay.")
END(L, "Signals can also be friendly.", "Reload,", "don't restart")

L = reel(6, "You close the laptop, your work stops", "The hang-up signal ends your programs; nohup or tmux keep them.", "You closed the laptop. The 3-hour copy is dead")
L.scene("a", "Why did it stop?", dict(type="stage", acc="blue", items=[dict(k="laptop", pos=[0, 2.6, 0], s=0.6, at="0", title="Terminal", fs=70, lines=[dict(t="ssh server", at="0", color="green", d=0), dict(t="copy ... 41 %", at="0", color="amber", d=10)]) , T("HUP: the line is dead", 0, 0.4, "0.1", 0.65, "red"), row("$ nohup ./copy.sh &", -1.2, "1.0", "green", h=0.62, hot=["1.0"]), T("ignores this signal", 0, -2.2, "1.0", 0.48, "soft", d=10), row("$ tmux", -3.4, "1.1", "blue", w=6.0, h=0.7, hot=["1.1"]), T("a room that stays open", 0, -4.3, "1.1", 0.48, "soft", d=10)]),
  "A copy on your server needs three hours. You close your laptop, and it's dead. Why did it stop? |When the connection is gone, your programs usually get a signal, hang up. It's from the time of the telephone. And most of them stop.",
  "|Write no hup in front, and the program ignores this signal. |Or start tmux first. That's a room on the server that stays open. You go home, you come back tomorrow, and everything is as before.")
END(L, "Long work belongs into tmux.", "Long work?", "tmux")
