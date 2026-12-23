"""Reels for Linux 03, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux terminal"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx03_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 3, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Terminal or shell?", "The terminal is the glass window. The shell is the clerk behind it. One picture to remember the difference.", "Terminal or shell? Most people mix them up")
L.scene("a", "Terminal or shell?", dict(type="stage", acc="violet", items=[lap([dict(t="", p="$", at="0")], y=0.0, s=1.04, fs=76, until="1.0"), T("what is this window?", 0, -2.7, "0.1", 0.72, "amber", until="1.0"),
    person(0, -3.4, "1", "blue", 1.05), T("you", 1.9, -3.4, "1", 0.6), dict(k="block", t="", pos=[0, -0.9, 0], size=[7.6, 0.24, 2.6], color="violet", glass=True, at="1.1", hot=["1.1", "2.1"]), T("glass window", -2.5, -0.2, "1.1", 0.56, "violet"), person(0, 1.4, "1.2", "green", 1.05), T("clerk", 1.9, 1.4, "1.2", 0.6), B("NEXT", 0, 4.0, "1.3", (3.6, 1.1, 0.6), "amber", hot=["1.3", "2.3"]),
    T("= terminal", 2.4, -0.2, "2.1", 0.68, "violet"), T("= shell", 1.9, 0.6, "2.2", 0.68, "green"), T("= prompt", 3.1, 3.2, "2.3", 0.62, "amber")]),
  "Is this |a terminal, a shell, or a prompt? It is all three. Here is one picture, and you never forget it.",
  "You stand in a bank. In front of you, |a glass window. Behind it, |a clerk. And above him, a sign. |Next, please.",
  "The window is |the terminal. It only shows. The clerk is |the shell. He understands. And the sign is |the prompt.")
END(L, "So when you type a command, the terminal shows it, and the shell understands it.", "Terminal shows.", "Shell understands.")

L = reel(2, "How do you read a Linux prompt?", "asha@lab:~/notes$ is a sentence. Who, on which machine, in which folder.", "What does this strange line in Linux mean?")
R = [("asha", 3.0, "green", "0.1", "who am I?"), ("lab", 1.0, "blue", "0.2", "which machine?"), ("~/notes", -1.0, "amber", "1.1", "which folder?"), ("$", -3.0, "violet", "1.2", "normal user")]
L.scene("a", "How do you read this line?", dict(type="stage", acc="amber", items=[T("asha@lab:~/notes$", 0, 4.6, "0", 0.95, "white", mono=True), *[B(t, -2.0, y, a, (4.4, 1.5, 0.8), c, mono=True, hot=[a]) for t, y, c, a, m in R], *[T(m, 2.45, y, a, 0.56, "soft") for t, y, c, a, m in R]]),
  "This strange line is a sentence. Can you read it? |Asha. That's who you are. At |lab. That's the machine.",
  ("After the two dots, |the folder where you stand. The small wave means, your home. And |the dollar says, a normal user, ready for a command.", ""))
L.scene("b", "And this sign?", dict(type="stage", acc="red", items=[B("#", 0, 1.6, "0", (3.6, 3.2, 1.4), "red", mono=True, h=1.6, hot=["0.1"]), T("root: the boss", 0, -1.2, "0.1", 0.9, "red"), T("slow down", 0, -2.6, "0.2", 0.9, "amber")]),
  "But if the last sign is a hash, |you are root. The boss of the system. He can also destroy everything. So |slow down.")
END(L, "Who, on which machine, in which folder. Read it before you press Enter.", "Read the prompt,", "then press Enter")

L = reel(3, "The wrong window", "In January 2017, a delete command ran on the wrong GitLab database machine. The prompt shows which machine you are on.", "The command went to the wrong window")
L.scene("a", "January 2017", dict(type="stage", acc="red", items=[
    B("db1", 0, 3.2, "0", (7.6, 1.8, 0.9), "green", sub="the real data, about 300 GB", hot=["0.1"], until="1.2"), B("db1", 0, 3.2, "1.2", (7.6, 1.8, 0.9), "red", sub="4.5 GB left", hot=["1.2"]), B("db2", 0, 0.6, "0", (7.6, 1.8, 0.9), "steel", sub="the copy", hot=["0.2"]),
    G("delete", 0, -2.6, "0.3", "red", s=1.3, to=[dict(at="1.1", pos=[0, 4.5, 1.2], len=30)]), T("which window?", 0, -3.9, "0.3", 0.75, "amber")]),
  "Can the wrong window delete a company's data? It happened at GitLab. They had |one machine with the real data, and |one with a copy. An engineer wanted to |delete the copy.",
  "But the command ran |in the wrong window. It was stopped after a second or two. From three hundred gigabytes, |four and a half were left.")
L.scene("b", "The prompt knew it", dict(type="stage", acc="green", items=[lap([dict(t="", p="you@db1:~$", at="0")], y=0.0, s=1.04, fs=72, title="example"), T("machine: db1", 0, -2.8, "0.1", 0.9, "green")]),
  "And the name of the machine? It's normally written in |the prompt. That's why, after that night, they wanted prompts in different colours.")
END(L, "Before you delete anything, read the name of the machine.", "Which machine?", "Read the prompt.")

L = reel(4, "Why is it called a terminal?", "Long ago, the terminal was a real machine at the end of a cable. Its short name tty still lives in Linux.", "Your Linux window still has the name of a 50 year old machine")
L.scene("a", "Why is it called a terminal?", dict(type="stage", acc="violet", items=[B("big computer", 0, 3.4, "0", (6.0, 1.9, 1.2), "steel", hot=["0.2"]), dict(k="wire", pts=[[0, 2.4, 0], [1.2, 1.2, 0.3], [0, 0.2, 0]], at="0.2", color="amber", r=0.09), dict(k="tty", pos=[0, -1.6, 0], rot=[0, 0.25, 0], s=1.25, at="0.1"), T("the end of the cable", 0, -4.6, "0.3", 0.7, "violet", z=2.0)]),
  "Why is the black window called a terminal? Long ago, people sat at |a machine with a keyboard and paper. A cable went |to one big computer. And this machine was at |the end of the cable. The terminal.")
L.scene("b", "The name is still there", dict(type="stage", acc="green", items=[lap([cmd("tty", "0.1"), out("/dev/pts/0", "0.2", "#4fd6a8")], y=0.0, s=1.04, fs=76), T("tty = teletype", 0, -2.8, "0.3", 0.9, "amber")]),
  "Today it's only a program. But ask Linux for the name of your window. |Type, t t y. |It answers. And t t y is the short form of |teletype, the old machine.")
END(L, "The machine is gone. The name stayed.", "The machine is gone.", "The name stayed.")

L = reel(5, "Why does this account have no shell?", "Accounts of services get /usr/sbin/nologin instead of a shell. A simple and strong defence.", "The account that nobody can log in to")
L.scene("a", "An account without a shell?", dict(type="stage", acc="green", items=[lap([out("www-data ...", "0", "white"), out("/usr/sbin/nologin", "0.2", "#f2b24a", hl="0.2")], y=0.0, s=1.04, fs=74, until="1.0"), T("the web server's account", 0, -2.7, "0.1", 0.66, "soft", until="1.0"),
    person(-2.4, 1.8, "1", "red", 1.3), dict(k="lock", pos=[2.2, 2.2, 0], at="1.1", s=1.5, color="amber"), T("no shell = no commands", 0, -1.4, "1.1", 0.72, "green"), T("account not available", 0, -2.8, "1.2", 0.62, "soft")]),
  "On a Linux server, this account belongs to |the web server. And at the place of the shell, it says, |no login. Why?",
  "A web server never types commands. So if somebody steals the password, and tries to log in, |there is no shell for him. He only reads, |this account is not available.")
END(L, "If an account never types, don't give it a shell. One closed door more.", "No need to type?", "No shell.")

L = reel(6, "What are bash, sh and zsh?", "bash, sh and zsh are different shells. One job, different programs. Which one should you learn first?", "bash, sh, zsh: which one should you learn?")
L.scene("a", "bash, sh or zsh?", dict(type="stage", acc="green", items=[*[B(t, 0, y, a, (7.4, 1.8, 0.9), c, sub=u, hot=[h]) for t, u, y, c, a, h in [("sh", "small, found almost everywhere", 3.2, "steel", "0", "0.1"), ("bash", "most Linux systems", 0.7, "green", "0", "0.2"), ("zsh", "Mac and Kali Linux", -1.8, "blue", "0", "0.3")]], G("ls", 0, -4.0, "1.1", s=1.3), T("all three understand it", 0, -5.0, "1.2", 0.6, "soft")]),
  "|S H, |bash, |Z shell. Three names. Do you have to learn three languages? No.",
  "All of them are shells. They read your line, and start the program. If you type |l s, |all three do the same. Only the habits are different, like three clerks in one bank.")
END(L, "Start with bash. It's on most servers, and almost everything also works in the others.", "Learn bash first.", "The rest is easy.")
