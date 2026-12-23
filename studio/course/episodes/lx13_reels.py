"""Reels for Linux 13, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "vim"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx13_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 13, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

key = lambda t, x, y, at, c="blue", w=2.6, **k: B(t, x, y, at, (w, 1.4, 0.9), c, mono=True, **k)
L = reel(1, "How do I get out of vim?", "Esc, then :wq to save and quit, or :q! to quit without saving.", "1 million people were trapped in here")
L.scene("a", "How do you get out?", dict(type="stage", acc="red", items=[lap([out("~", "0"), out("~", "0"), out("exit quit help", "0.1", "#f2b24a"), out("E37: No write since last change", "0.1", "#ff6b6b")], y=1.4, s=0.95, fs=56, title="vim", until="1.0"), T("1,000,000 people asked", 0, -2.4, "0.2", 0.65, "amber", until="1.0"), key("Esc", 0, 3.4, "1.0", "red", 3.4, hot=["1.0"]), key(":wq", 0, 1.4, "1.1", "green", 5.0, sub="write and quit", hot=["1.1"]), key(":q!", 0, -0.6, "1.2", "amber", 5.0, sub="quit, save nothing", hot=["1.2"]), key("Enter", 0, -2.6, "1.3", "blue", 3.8, hot=["1.3"])]),
  "You're in vim, and nothing works. |Not exit, not quit, not help. You're not alone. In twenty seventeen, |more than one million people had asked this question on Stack Overflow.",
  "|Press escape. Always first. Then |colon, W Q. That means write, and quit. Or |colon, Q, exclamation mark. Quit, and throw my changes away. |Then enter. You're free.")
END(L, "Escape, colon, W Q. That's the way out.", "Esc  :wq", "and you are out")

L = reel(2, "Why does vim go crazy when you type?", "vim has two modes: in normal mode keys are commands, in insert mode keys are letters.", "Why does vim go crazy when you type?")
L.scene("a", "Why does it do that?", dict(type="stage", acc="violet", items=[B("normal mode", 0, 3.6, "0.1", (7.4, 1.5, 0.9), "violet", sub="keys are commands", hot=["0.1"]), key("d d", -2.0, 1.7, "0.2", "violet", 3.4, sub="cuts a line"), key("u", 2.0, 1.7, "0.2", "violet", 3.4, sub="undo", d=10), W(-2.0, 0.8, -0.5, "1.0", "green"), T("i", -2.9, 0.15, "1.0", 0.9, "green", mono=True), W(2.0, -0.5, 0.8, "1.1", "red"), T("Esc", 3.1, 0.15, "1.1", 0.65, "red", mono=True), B("insert mode", 0, -1.4, "1.0", (7.4, 1.5, 0.9), "green", sub="keys are letters", hot=["1.0"])]),
  "You type a word in vim, and lines disappear. Why? Because you start in |the normal mode. There, keys are not letters, they're commands. |D D cuts a whole line, and U brings it back.",
  "|Press I, for insert. Now the keys write letters. And |escape brings you back to the commands. That's the whole secret. One keyboard, two jobs.")
END(L, "I to write, escape for commands.", "i = write", "Esc = commands")

L = reel(3, "750 websites showed their passwords", "A vim swap file on a web server can show the source of a page. Found by Hanno Böck in 2017.", "This hidden file showed their passwords")
L.scene("a", "How could that happen?", dict(type="stage", acc="red", items=[B("config.php", 0, 3.8, "0", (7.6, 1.3, 0.8), "blue", mono=True, sub="with a password in it"), W(0, 3.1, 2.4, "0.1", "amber"), B(".config.php.swp", 0, 1.6, "0.1", (7.8, 1.3, 0.8), "amber", mono=True, sub="vim's safety copy", hot=["0.1"]), T("connection lost: it stays", 0, 0.3, "0.2", 0.6, "red"), B("the web server sends it", 0, -1.4, "1.0", (7.8, 1.2, 0.8), "red", hot=["1.0"]), T("750 websites", 0, -2.8, "1.1", 0.9, "red"), T("never edit on the live server", 0, -4.1, "1.2", 0.52, "green")]),
  "Somebody edits a file on a web server with vim. In it is a password. |Vim writes a safety copy next to it. Normally it disappears. But |if the connection breaks, it stays there.",
  "|And the web server gives it to everybody who asks. In twenty seventeen, a researcher found this |on about seven hundred fifty popular websites. |So don't edit on the live server, and refuse all names with a dot.")
END(L, "Your tools leave files behind. Know them.", "Look for", "forgotten files")

L = reel(4, "The file that can lock you out", "visudo edits a copy of the sudoers file, checks it, and only then replaces it.", "One wrong sign, and you are locked out")
L.scene("a", "How do you edit it safely?", dict(type="stage", acc="green", items=[B("/etc/sudoers", 0, 3.8, "0", (7.6, 1.3, 0.8), "red", mono=True, sub="who may become root"), T("one wrong sign: no sudo", 0, 2.5, "0.1", 0.6, "red"), *[B(t, 0, 0.9 - i * 1.6, a, (7.6, 1.25, 0.8), c, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("copy", "you change only this", "1.0", "blue"), ("check", "is every line right?", "1.1", "amber"), ("replace", "only when it is right", "1.2", "green")])], T("visudo", 0, -4.1, "0.2", 0.9, "green", mono=True)]),
  "This file says who may work as root. |One wrong sign in it, and nobody can use sudo any more. You're locked out. So never open it directly. |Use the command, V I sudo.",
  "|It gives you a copy. When you save, |it checks every line. And only if everything is right, |it replaces the real file.")
END(L, "Copy, check, replace. A good rule for every important file.", "First check,", "then replace")

L = reel(5, "Why h j k l?", "vi was written in 1976 on a terminal with arrows printed on the keys h, j, k and l.", "Why does vim move with h j k l?")
L.scene("a", "Why these letters?", dict(type="stage", acc="blue", items=[*[key(t, -3.0 + i * 2.0, 3.4, "0", "blue", 1.7) for i, t in enumerate(["h", "j", "k", "l"])], *[T(t, -3.0 + i * 2.0, 2.1, "0.1", 0.5, "green", d=i * 5) for i, t in enumerate(["left", "down", "up", "right"])], dict(k="oldpc", pos=[0, -0.8, 0], s=0.8, at="1.0"), T("1976: arrows printed on the keys", 0, -4.3, "1.1", 0.5, "amber")]),
  "In vim, you can move with H, J, K and L. |Left, down, up, right. Why these four letters? They don't stand for anything.",
  "|In nineteen seventy six, Bill Joy wrote vi on an old terminal. It had no separate arrow keys. |The arrows were printed on exactly these four letters. The terminal is gone. The keys have stayed.")
END(L, "Many strange things in Linux are just old, and worked well.", "Old keyboard,", "still in use")

L = reel(6, "Terminal frozen? Do this", "Ctrl+S stops the output of a terminal, Ctrl+Q lets it go on.", "Pressed Ctrl+S? Your terminal is not dead")
L.scene("a", "Why is it frozen?", dict(type="stage", acc="amber", items=[lap([cmd("nano notes.txt", "0"), out("...", "0.1", "#ff6b6b")], y=1.7, s=0.9, fs=66), T("Ctrl + S = save?", 0, -1.7, "0.1", 0.7, "red", until="1.0"), B("Ctrl + S", 0, -1.5, "1.0", (7.4, 1.3, 0.8), "red", mono=True, sub="stop the output", hot=["1.0"]), B("Ctrl + Q", 0, -3.3, "1.1", (7.4, 1.3, 0.8), "green", mono=True, sub="go on", hot=["1.1"])]),
  "You work in the terminal, and you want to save, like in every other program. |Control S. And suddenly everything is frozen. No key works. Is your computer dead?",
  "No. |In many terminals, control S means, stop the output. It's a rule from the time of the old terminals. |Press control Q, and it goes on. Nothing is lost.")
END(L, "Control S stops. Control Q goes on.", "Frozen?", "Press Ctrl + Q")
