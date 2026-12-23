"""Reels for Linux 28, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "sudo"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx28_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 28, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Why sudo wants YOUR password", "sudo checks that it is really you, then a list, then it writes a record.", "sudo wants your password, not root's. Why?")
L.scene("a", "Why your own one?", dict(type="stage", acc="green", items=[B("1  is it really you?", 0, 3.6, "0.1", (8.2, 1.4, 0.8), "blue", sub="your own password", hot=["0.1"]), B("2  may you do this?", 0, 1.7, "0.2", (8.2, 1.4, 0.8), "amber", sub="a list: /etc/sudoers", hot=["0.2"]), B("3  write it down", 0, -0.2, "0.3", (8.2, 1.4, 0.8), "violet", sub="who, when, what"), B("4  one command as root", 0, -2.1, "1.0", (8.2, 1.4, 0.8), "red", hot=["1.0"]), T("then you are you again", 0, -3.8, "1.1", 0.6, "green")]),
  "You need the power of root, and sudo asks for your own password. Why your own one? |It only wants to know if it's really you, and not somebody who walked past your desk. |Then it looks into a list. May you do this? |And it writes it down.",
  "|Then it runs this one command as root. |After that, you're a normal user again. So nobody has to share the password of root, and every command has a name.")
END(L, "Your password proves that it's you.", "Your password", "= it's you")

L = reel(2, "su or sudo?", "su needs the other user's password and leaves no name, sudo needs yours and writes it down.", "su and sudo. Only one tells who did it")
L.scene("a", "What is the difference?", dict(type="stage", acc="blue", items=[B("su", 0, 3.7, "0.1", (7.6, 1.3, 0.8), "red", mono=True, h=0.9), T("the password of the other user", 0, 2.4, "0.1", 0.5, "soft", d=8), T("until you type exit", 0, 1.6, "0.2", 0.5, "soft"), B("sudo", 0, -0.2, "1.0", (7.6, 1.3, 0.8), "green", mono=True, h=0.9, hot=["1.0"]), T("your own password", 0, -1.5, "1.0", 0.5, "soft", d=8), T("one command, and it's over", 0, -2.3, "1.1", 0.5, "soft"), T("with a record of your name", 0, -3.7, "1.2", 0.56, "green")]),
  "S U and sudo. Both can make you root. What's the difference? |With S U, you become another user, and you need their password. |And you stay it, until you type exit.",
  "|With sudo, you need only your own password. |It's for one command, and then it's over. |And there's a record with your name. If five people share the password of root, you never know who did it.")
END(L, "S U changes who you are. Sudo lends you power.", "su: be root", "sudo: borrow it")

L = reel(3, "sudo echo > file: Permission denied?", "The redirect is done by your shell, not by sudo; use sudo tee.", "You wrote sudo. It is refused anyway!")
L.scene("a", "Why is it refused?", dict(type="stage", acc="amber", items=[row("sudo echo hi > /etc/motd", 3.9, "0", "steel", w=8.8, h=0.5), T("Permission denied", 0, 2.7, "0", 0.65, "red", d=12), B("sudo echo hi", 0, 1.2, "0.1", (6.8, 1.1, 0.8), "green", mono=True, sub="as root"), B("> /etc/motd", 0, -0.5, "0.2", (6.8, 1.1, 0.8), "red", mono=True, sub="your shell. as you!", hot=["0.2"]), row("echo hi | sudo tee /etc/motd", -2.5, "1.0", "green", w=8.9, h=0.45, hot=["1.0"]), T("now tee opens it, as root", 0, -3.7, "1.0", 0.52, "green", d=14)]),
  "There's sudo in front, and still, it's refused. Why? |Echo runs as root, that's true. |But the arrow doesn't belong to echo. Your shell opens the file, before anything else happens. And your shell is only you.",
  "|Send the text through a pipe to T, and run T with sudo. T opens the file itself, as root. Now it works.")
END(L, "The arrow belongs to your shell.", "Send it to", "sudo tee")

L = reel(4, "Why nobody can guess root on Ubuntu", "Ubuntu locks root's password, so there is nothing to guess.", "Attackers try 'root' all day. On Ubuntu, for nothing")
L.scene("a", "Why for nothing?", dict(type="stage", acc="green", items=[row("login: root   password: 123", 3.8, "0", "red", w=8.8, h=0.48), row("login: root   password: qwe", 2.7, "0", "red", w=8.8, h=0.48, d=10), row("login: root   password: ...", 1.6, "0", "red", w=8.8, h=0.48, d=20), row("root:!:...", -0.1, "0.1", "green", w=6.0, h=0.75, hot=["0.1"]), T("locked: no password fits", 0, -1.4, "0.1", 0.55, "green", d=12), T("they need your name, too", 0, -2.9, "1.0", 0.55, "amber"), T("and you have sudo", 0, -3.9, "1.1", 0.6, "green")]),
  "Every Linux has a user called root. So attackers try exactly this name. On Ubuntu, for nothing. Why? |The password of root is locked. This exclamation mark means, no password of this world fits. There's nothing to guess.",
  "|So they first have to find out your name, and then your password. |And you lose nothing, because you have sudo. The documentation of Ubuntu gives this as a reason itself.")
END(L, "No password, nothing to guess.", "Nothing to", "guess")

L = reel(5, "A small rule that gives everything", "Allowing an editor or less via sudo gives a root shell; use sudoedit or a group.", "'She may only edit this one file.' Really?")
L.scene("a", "What is wrong with it?", dict(type="stage", acc="red", items=[row("anna: sudo vim shop.conf", 3.9, "0", "amber", w=8.6, h=0.52), T("looks strict", 0, 2.8, "0", 0.55, "soft", d=10), B("vim runs as root", 0, 1.3, "0.1", (7.6, 1.2, 0.8), "red"), T("open any other file: yes", 0, 0.0, "0.2", 0.55, "red"), T("start a shell: yes, as root", 0, -0.9, "0.2", 0.55, "red", d=12), row("anna: sudoedit shop.conf", -2.6, "1.0", "green", w=8.6, h=0.52, hot=["1.0"]), T("anna edits only a copy", 0, -3.8, "1.0", 0.55, "green", d=12)]),
  "Anna may use sudo only for this editor, and this one file. It looks strict. What's wrong with it? |The editor runs as root. |And an editor can open other files, and even start a shell. So Anna has the whole machine.",
  "|There's a right tool for it, sudo edit. Anna works on a copy, as a normal user, and only the result is put back. If you check a server, with permission, ask at every rule, what else can this program do?")
END(L, "Ask what else the program can do.", "What else can", "it do?")

L = reel(6, "This incident will be reported", "The message only means that it is written into the log.", "'This incident will be reported.' To whom?")
L.scene("a", "To the police?", dict(type="stage", acc="violet", items=[row("$ sudo ls", 3.9, "0", "steel", h=0.65), T("asha is not in the sudoers file.", 0, 2.7, "0", 0.45, "red", mono=True, d=10), T("This incident will be reported.", 0, 2.0, "0", 0.45, "red", mono=True, d=16), T("no police!", 0, 0.5, "0.1", 0.9, "green"), T("one line in the log", 0, -0.6, "0.1", 0.6, "soft", d=12), row("sudo usermod -aG sudo asha", -2.3, "1.0", "green", w=8.8, h=0.47, hot=["1.0"]), T("by an admin. then log in again", 0, -3.5, "1.0", 0.5, "amber", d=12)]),
  "You type sudo for the first time, and Linux says, this incident will be reported. To whom? To the police? |No! It's only one line in the log. The administrator of this computer can read it.",
  "Do you need the rights? |Then somebody who already has them puts you into the group sudo, and you log in again. And for a defender, many such lines in one night are a sign that somebody is trying doors.")
END(L, "Reported means, written into the log.", "Only a line", "in the log")
