"""Reels for Linux 17, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "stdout stderr"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx17_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 17, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "This line deletes your list", "The shell empties the file before sort can read it.", "Never sort a file like this")
L.scene("a", "Why is the file empty?", dict(type="stage", acc="red", items=[B("sort names.txt > names.txt", 0, 3.8, "0", (8.8, 1.2, 0.8), "steel", mono=True, h=0.5), B("names.txt", 0, 2.0, "0", (7.0, 1.3, 0.8), "blue", mono=True, sub="200 names", until="0.1"), B("names.txt", 0, 2.0, "0.1", (7.0, 1.3, 0.8), "red", mono=True, sub="0 bytes", hot=["0.1"]), T("1  the shell empties the file", 0, 0.3, "1.0", 0.55, "red"), T("2  sort starts: nothing to read", 0, -0.9, "1.1", 0.55, "amber"), B("sort names.txt > new.txt", 0, -3.0, "1.2", (8.8, 1.2, 0.8), "green", mono=True, h=0.52, hot=["1.2"])]),
  "You want to sort a list of two hundred names, and write it back into the same file. You press enter, and |the file is empty. Why?",
  "|The shell reads the arrow first. It opens the file, and empties it. |Only then does sort start, and there's nothing left. |So always write into a new file.")
END(L, "The arrow empties the file before the command starts.", "First the arrow,", "then the command")

L = reel(2, "Why do errors ignore the arrow?", "Results and errors use two different channels.", "You save the output, but errors still show?")
L.scene("a", "Why is it still there?", dict(type="stage", acc="amber", items=[B("ls nothing > out.txt", 0, 3.8, "0", (8.6, 1.2, 0.8), "steel", mono=True, h=0.6), T("cannot access 'nothing'", 0, 2.5, "0.1", 0.5, "red", mono=True), B("ls", 0, 0.8, "1.0", (3.4, 1.3, 0.8), "blue", mono=True), P([[-0.8, 0.1, 0.2], [-1.6, -0.5, 0.4], [-2.1, -1.1, 0.2]], "1.0", "green"), P([[0.8, 0.1, 0.2], [1.6, -0.5, 0.4], [2.1, -1.1, 0.2]], "1.1", "red"), B("1: results", -2.2, -1.8, "1.0", (4.0, 1.2, 0.8), "green", h=0.5), B("2: errors", 2.2, -1.8, "1.1", (4.0, 1.2, 0.8), "red", h=0.5, hot=["1.1"]), T("add  2>&1  : both in the file", 0, -3.6, "1.2", 0.55, "amber")]),
  "You send the output of a command into a file. But |the error is still on the screen. Why is it still there?",
  "Every program has two exits. |Channel one for results, |and channel two for errors. The arrow only turned channel one. |Write two, arrow, and one behind it, and both go into the file.")
END(L, "Two exits. One arrow turns only one of them.", "1 = results", "2 = errors")

L = reel(3, "2>&1 explained", "Read redirections from left to right.", "2>&1 finally makes sense")
L.scene("a", "What does this mean?", dict(type="stage", acc="violet", items=[B("> all.txt  2>&1", 0, 3.6, "0", (8.4, 1.3, 0.8), "green", mono=True, h=0.68), T("1 goes to the file", 0, 2.1, "0.1", 0.62, "green"), T("2 goes where 1 goes: file", 0, 1.1, "0.2", 0.62, "green"), B("2>&1  > all.txt", 0, -1.0, "1.0", (8.4, 1.3, 0.8), "red", mono=True, h=0.68, hot=["1.0"]), T("2 goes where 1 goes: screen", 0, -2.4, "1.1", 0.6, "red"), T("then 1 goes to the file", 0, -3.4, "1.2", 0.6)]),
  "You see this in every script. What does it mean? Read it from left to right. |Channel one, the results, goes into the file. |Channel two, the errors, goes to the same place. So both are in the file.",
  "|Now turn it around. |The errors go where one goes, and that's still the screen. |Then one is turned to the file, but two stays behind. So the order decides.")
END(L, "First the file. Then two, to the same place.", "Read it from", "left to right")

L = reel(4, "The backup that failed in silence", "GitLab 2017: the backup failed, and the error mails were rejected.", "The backup failed every day. Nobody knew")
L.scene("a", "How could that happen?", dict(type="stage", acc="red", items=[B("backup", 0, 3.8, "0", (7.0, 1.2, 0.8), "red", sub="stops with an error"), W(0, 3.1, 2.5, "0.1", "red"), B("e-mail with the error", 0, 1.8, "0.1", (7.6, 1.2, 0.8), "amber", hot=["0.1"]), W(0, 1.1, 0.5, "0.2", "red"), B("rejected", 0, -0.2, "0.2", (7.0, 1.2, 0.8), "steel", sub="by the mail server", hot=["0.2"]), T("silence is not success", 0, -2.0, "1.0", 0.72, "amber"), T("test: can you restore it?", 0, -3.4, "1.1", 0.65, "green")]),
  "Twenty seventeen. GitLab, a big platform for programmers, needs its backup. But there is none. The program had stopped with an error. |It even sent an e-mail. |But the mail server rejected it. So nobody knew.",
  "|No message doesn't mean that everything is fine. Send the errors to a place where you really look. |And test it. Can you restore the backup?")
END(L, "An error that nobody sees is the worst error.", "Silence is", "not success")

L = reel(5, "A file that can only grow", "chattr +a makes a log append only.", "A Linux file that nobody can empty")
L.scene("a", "How do you protect a log?", dict(type="stage", acc="green", items=[B("> auth.log", 0, 3.8, "0.1", (7.0, 1.2, 0.8), "red", mono=True, sub="all traces gone", hot=["0.1"]), B("sudo chattr +a auth.log", 0, 1.6, "1.0", (8.6, 1.3, 0.8), "green", mono=True, h=0.55, hot=["1.0"]), T(">>   works", 0, -0.2, "1.1", 0.85, "green", mono=True), T(">    not permitted", 0, -1.6, "1.2", 0.75, "red", mono=True), T("and send a copy to another machine", 0, -3.3, "1.3", 0.48, "amber")]),
  "After a break-in, many attackers want to remove their traces. |One arrow, and the diary of all logins is empty. How do you protect it?",
  "|With this switch, the file can only grow. |A new line at the end, yes. |Emptying it, operation not permitted. |Root could take the switch away, so also send a copy to another machine. Do this only on your own systems.")
END(L, "A good log can only grow.", "Add: yes", "Empty: no")

L = reel(6, "sudo, and still Permission denied?", "The shell opens the file, not sudo. Use tee.", "sudo, but still: Permission denied?")
L.scene("a", "Why is it refused?", dict(type="stage", acc="violet", items=[B("sudo echo hi > /etc/x", 0, 3.8, "0", (8.6, 1.2, 0.8), "red", mono=True, h=0.58), T("Permission denied", 0, 2.6, "0.1", 0.6, "red", mono=True), B("sudo", -2.2, 0.9, "1.0", (3.8, 1.3, 0.8), "blue", mono=True, sub="only for echo"), B(">", 2.2, 0.9, "1.1", (3.8, 1.3, 0.8), "red", mono=True, sub="your shell, no rights", hot=["1.1"]), B("echo hi | sudo tee /etc/x", 0, -1.6, "1.2", (8.8, 1.3, 0.8), "green", mono=True, h=0.5, hot=["1.2"]), T("now tee opens the file, as root", 0, -3.0, "1.2", 0.5, "green", d=16)]),
  "You write sudo in front of the line, and still get, |permission denied. Why is it refused?",
  "|Sudo is only for the command echo. |But the file is opened by your own shell, and that has no special rights. |So let tee open the file, and give the rights to tee.")
END(L, "Sudo helps the command, not the arrow.", "The arrow is", "your shell")
