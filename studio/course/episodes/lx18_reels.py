"""Reels for Linux 18, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux pipes"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx18_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 18, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Who attacked this server last night?", "grep, sort, uniq: count the failed logins for every address.", "412 break-in attempts. Find them in one line")
L.scene("a", "Who was it?", dict(type="stage", acc="red", items=[B("auth.log", 0, 4.0, "0", (7.4, 1.2, 0.8), "steel", mono=True, sub="516 lines"), *[B(t, 0, 2.4 - i * 1.35, a, (7.8, 1.05, 0.8), c, mono=True, h=0.55, hot=[a]) for i, (t, a, c) in enumerate([('grep "Failed"', "0.1", "blue"), ("| sort | uniq -c", "0.2", "green"), ("| sort -nr", "0.3", "violet")])], T("412  203.0.113.7", 0, -2.1, "1.0", 0.75, "red", mono=True), T("96  198.51.100.23", 0, -3.2, "1.0", 0.6, "amber", mono=True, d=8)]),
  "More than five hundred lines in the login diary of a server. Who tried to get in? |First, keep only the failed logins, and cut out the address. |Then sort them, and count the same ones. |And put the biggest number first.",
  "|One address tried it four hundred and twelve times. Now you know whom to block. No special program, only small tools in a row.")
END(L, "Small tools in a row give big answers.", "Small tools,", "big answer")

L = reel(2, "2 seconds + 2 seconds = ?", "Programs in a pipe run at the same time.", "2 + 2 seconds = 2 seconds?!")
L.scene("a", "How long does it take?", dict(type="stage", acc="green", items=[B("sleep 2 | sleep 2", 0, 3.6, "0", (8.4, 1.3, 0.8), "steel", mono=True, h=0.65), T("4 seconds?", 0, 1.8, "0", 0.9, "soft", until="0.1", d=14), T("2.0 seconds", 0, 1.8, "0.1", 1.0, "green"), B("wash", -2.3, -0.4, "1.0", (3.8, 1.3, 0.8), "blue"), P([[-0.4, -0.4, 0.2], [0, -0.3, 0.3], [0.4, -0.4, 0.2]], "1.0", "amber"), B("cut", 2.3, -0.4, "1.0", (3.8, 1.3, 0.8), "green"), T("side by side, like a kitchen", 0, -2.0, "1.0", 0.58, "amber", d=12), T("the first results come at once", 0, -3.3, "1.1", 0.55, "green")]),
  "Two programs in a pipe, and each one waits two seconds. How long does it take? Four? |No, two! Why?",
  "Because both start at the same time. |Like in a kitchen. One washes the vegetables, the other one already cuts. |So you see the first results while the left program is still reading.")
END(L, "In a pipe, everybody works at the same time.", "Not one by one,", "side by side")

L = reel(3, "The backup says 'all right' and is empty", "A pipe only reports the last program. Use set -o pipefail.", "Backup: OK. The file: 45 bytes")
L.scene("a", "Why does nobody notice?", dict(type="stage", acc="amber", items=[B("tar", -2.4, 3.6, "0", (3.8, 1.4, 0.8), "red", mono=True, sub="error!", hot=["0"]), P([[-0.5, 3.6, 0.2], [0, 3.7, 0.3], [0.5, 3.6, 0.2]], "0", "amber"), B("gzip", 2.4, 3.6, "0", (3.8, 1.4, 0.8), "green", mono=True, sub="fine"), T("result: 0 = all right", 0, 1.9, "0.1", 0.72, "red"), T("file: 45 bytes", 0, 0.8, "0.2", 0.72, "amber"), T("only the last one is asked", 0, -0.9, "1.0", 0.6), B("set -o pipefail", 0, -2.7, "1.1", (8.0, 1.3, 0.8), "green", mono=True, hot=["1.1"])]),
  "A backup script packs a folder, and pipes it into G zip. The folder is missing, so the first program fails. But the line says, |all right! |And the file has forty five bytes. Why does nobody notice?",
  "|Because the shell only asks the last program in the row. And that one was happy. |This line in your bash script repairs it. Now everybody is asked.")
END(L, "One fails, the whole line fails. That's what you want.", "Ask them all:", "pipefail")

L = reel(4, "A server can see that you pipe into bash", "Bash reads slower than a person's download, and a server can measure that.", "This website lies only to your terminal")
L.scene("a", "How does it know?", dict(type="stage", acc="violet", items=[B("curl ... | bash", 0, 3.8, "0", (8.0, 1.2, 0.8), "red", mono=True), T("bash runs line 1, and waits", 0, 2.3, "1.0", 0.56), T("the pipe is full", 0, 1.3, "1.1", 0.56, "amber"), T("the reading stops: measured!", 0, 0.3, "1.2", 0.56, "red"), T("browser: harmless page", 0, 4.9 - 6.2, "0.1", 0.56, "green"), T("bash: other lines", 0, -2.2, "0.2", 0.56, "red"), B("save, read, then run", 0, -3.9, "1.3", (8.0, 1.2, 0.8), "green", hot=["1.3"])]),
  "You look at a script in your browser. |Harmless. Then you pipe the same address into bash, |and get something else. How does the server know?",
  "|Bash works on the first lines while the rest is coming. |Then the pipe is full, |and the reading stops for a moment. A bad server can measure that. |So save the script, read this file, and only then run it.")
END(L, "What you read must be what you run.", "Save it, read it,", "then run it")

L = reel(5, "| or > ? One sign, big difference", "> writes into a file, | starts a program.", "One wrong sign, and you get a strange file")
L.scene("a", "What is the difference?", dict(type="stage", acc="blue", items=[B("ls > wc", 0, 3.4, "0.1", (7.6, 1.4, 0.8), "red", mono=True, sub="into a file with the name wc", hot=["0.1"]), B("ls | wc", 0, 1.2, "0.2", (7.6, 1.4, 0.8), "green", mono=True, sub="into the program wc", hot=["0.2"]), T(">  file", -2.2, -1.0, "1.0", 0.85, "red"), T("|  program", 2.2, -1.0, "1.1", 0.85, "green"), T("channel 1 of the left", 0, -2.6, "1.2", 0.55, "amber"), T("= channel 0 of the right", 0, -3.4, "1.2", 0.55, "amber")]),
  "Two lines that look nearly the same. What's the difference? |With the arrow, you get a new file with the name W C. |With the bar, the program W C starts, and counts.",
  "|Arrow, to a file. |Bar, to a program. |The bar connects the output of the left one with the input of the right one. And no file is needed in between.")
END(L, "Arrow to a file, bar to a program.", ">  file", "|  program")

L = reel(6, "Why does this pipe do nothing?", "Some programs never read their input. xargs puts the lines behind the command.", "You pipe names into it, and it ignores you")
L.scene("a", "Why does it not listen?", dict(type="stage", acc="amber", items=[B("echo a.txt | ls -l", 0, 3.6, "0", (8.4, 1.3, 0.8), "red", mono=True, h=0.6), T("ls never reads channel 0", 0, 2.1, "1.0", 0.58, "red"), T("it wants the name behind it", 0, 1.1, "1.1", 0.55), B("echo a.txt | xargs ls -l", 0, -0.9, "1.2", (8.8, 1.3, 0.8), "green", mono=True, h=0.5, hot=["1.2"]), T("= ls -l a.txt", 0, -2.4, "1.3", 0.75, "green", mono=True)]),
  "You pipe the name of a file into L S, and it doesn't care. It just shows the whole folder. Why does it not listen?",
  "Many programs |never read channel zero. |They want the name behind the command. |X args is the helper. It takes what comes through the pipe, |and writes it behind the command. Done.")
END(L, "It wants names, not input? Take X args.", "Wants names?", "xargs")
