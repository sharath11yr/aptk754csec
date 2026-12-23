"""Reels for Linux 38, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "ports"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx38_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 38, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "One wrong address opened 20,000 databases", "0.0.0.0 is open to everybody; 127.0.0.1 only inside.", "20,000 databases, emptied. No trick needed")
L.scene("a", "What was wrong?", dict(type="stage", acc="red", items=[row("0.0.0.0:27017", 3.8, "0.1", "red", w=8.0, h=0.75, hot=["0.1"]), T("open to everybody, no password", 0, 2.7, "0.1", 0.5, "red", d=10), T("robots try every address", 0, 1.4, "0.2", 0.6, "amber"), T("all data gone. pay!", 0, 0.4, "0.2", 0.6, "red", d=16), row("127.0.0.1:27017", -1.6, "1.0", "green", w=8.0, h=0.7, hot=["1.0"]), T("only inside this machine", 0, -2.7, "1.0", 0.55, "green", d=10), row("sudo ss -tulpn", -4.0, "1.1", "blue", w=8.0, h=0.65)]),
  "Twenty seventeen. More than twenty thousand databases were emptied. What was wrong? |This. Four zeros mean, open to everybody. And there was no password. |Robots tried every address in the internet, one after the other.",
  "|This is the right way. One two seven, and only programs on the same machine can reach it. |And with S S, you see all your doors. Look at the address in front of every one.")
END(L, "Four zeros are open to the world.", "0.0.0.0 =", "everybody")

L = reel(2, "Address already in use: who is there?", "ss -tlnp shows which program holds the port.", "Address already in use. By whom?")
L.scene("a", "Who sits there?", dict(type="stage", acc="amber", items=[row("Address already in use", 3.8, "0", "red", h=0.6), T("one door, one program", 0, 2.6, "0.1", 0.62, "amber"), row("sudo ss -tlnp | grep :80", 1.0, "0.2", "green", w=8.8, h=0.52, hot=["0.2"]), B("apache2", 0, -0.8, "1.0", (7.4, 1.4, 0.8), "blue", mono=True, sub="pid 771", h=0.75, hot=["1.0"]), T("stop it, or take another door", 0, -2.8, "1.1", 0.56, "green")]),
  "You start your web server, and it doesn't want to. Address already in use. Who sits there? |A door can only belong to one program. |So ask S S. Only the doors where somebody listens, with the program, and take the line with your number.",
  "|There it is, with its name and its number. An old web server that somebody forgot. |Now decide. Stop it, or take another door for yours. No restart, no guessing.")
END(L, "Don't guess, ask S S.", "ss -tlnp:", "who has the door?")

L = reel(3, "What is a port? In 40 seconds", "The address finds the house, the port finds the door.", "One computer, 65,536 doors")
L.scene("a", "Which door is yours?", dict(type="stage", acc="blue", items=[row("192.168.1.20 : 443", 3.8, "0", "blue", h=0.65), T("the house", -2.2, 2.7, "0.1", 0.55, "blue"), T("the door", 2.8, 2.7, "0.2", 0.55, "green"), *[row(t, 1.4 - i * 1.2, a, c, w=7.4, h=0.55, hot=[a]) for i, (t, a, c) in enumerate([("22    remote login", "1.0", "amber"), ("80    web, open", "1.0", "red"), ("443   web, encrypted", "0.3", "green")])], T("no program behind it: closed", 0, -2.8, "1.1", 0.56, "soft")]),
  "One computer has more than sixty five thousand doors. Which one do you use when you open a website? |The address leads to the house, |and the number behind it leads to the door. |Four hundred and forty three. There sits the web server, with encryption. Your browser knows this number.",
  "|Twenty two is the remote login, eighty the web without encryption. |And if no program listens behind a door, it's closed. So a door is open only because of a program.")
END(L, "The address is the house, the port is the door.", "Address = house", "port = door")

L = reel(4, "Your server calls a stranger", "ss -tnp shows established connections and programs.", "bash is talking to a stranger. On your server")
L.scene("a", "How do you see that?", dict(type="stage", acc="red", items=[row("sudo ss -tnp", 3.8, "0.1", "green", h=0.7, hot=["0.1"]), B("sshd  <-  192.168.1.5", 0, 2.0, "0.2", (8.4, 1.2, 0.8), "steel", mono=True, h=0.5, sub="your own laptop"), B("bash  ->  203.0.113.66", 0, 0.1, "0.3", (8.4, 1.2, 0.8), "red", mono=True, h=0.5, sub="who is that?", hot=["0.3"]), T("a shell, controlled from outside", 0, -1.6, "1.0", 0.55, "red"), T("keep the evidence, call for help", 0, -3.2, "1.1", 0.53, "amber")]),
  "Everything looks fine on your server. But is somebody talking to it right now? How do you see that? |S S, without the L. Now it shows conversations, not doors. |Your own login, from your laptop. Good. |And here, bash talks to an unknown address!",
  "|Bash is your shell. If it talks to a stranger, somebody may be typing commands from there. |Look who started it, save this output, and call for help before you change anything.")
END(L, "Look who listens, and who talks.", "Who listens?", "Who talks?")

L = reel(5, "Refused or silence? Two different answers", "nc -zv: open, refused, or filtered by a firewall.", "Refused is good news. Silence is not")
L.scene("a", "What do they tell you?", dict(type="stage", acc="violet", items=[row("nc -zv 192.168.1.20 443", 4.0, "0", "steel", w=8.8, h=0.52), B("succeeded", 0, 2.3, "0.1", (8.0, 1.2, 0.8), "green", sub="somebody listens", hot=["0.1"], h=0.6), B("refused", 0, 0.5, "0.2", (8.0, 1.2, 0.8), "amber", sub="the machine is there, the door is closed", hot=["0.2"], h=0.6), B("silence", 0, -1.3, "0.3", (8.0, 1.2, 0.8), "red", sub="a firewall, or no way at all", hot=["0.3"], h=0.6), T("only your own machines", 0, -3.2, "1.0", 0.6, "soft"), T("or with permission", 0, -4.0, "1.0", 0.5, "soft", d=8)]),
  "You knock on a door of a server. There are three answers. What do they tell you? |Succeeded. Somebody listens. |Refused. That's good news, too. The machine is there, and has answered, only this door is closed. Your program isn't running. |And silence means, a firewall throws you away, or there's no way at all.",
  "So with refused, you look at the program. With silence, you look at the way. |But please, only knock on your own machines, or with permission.")
END(L, "Refused means, the way is fine.", "Refused: program", "Silence: the way")

L = reel(6, "1000 people, one door. How?", "A connection is two addresses and two ports.", "Everybody uses port 443. Why is nothing mixed up?")
L.scene("a", "How does the server know you?", dict(type="stage", acc="green", items=[row("you : 50112", 3.8, "0.1", "blue", w=6.6, h=0.65), T("tab 1", 0, 2.95, "0.1", 0.4, "soft"), row("you : 50113", 2.0, "0.2", "blue", w=6.6, h=0.65), T("tab 2", 0, 1.15, "0.2", 0.4, "soft"), row("friend : 41020", 0.2, "0.2", "violet", w=6.6, h=0.6, d=14), W(0, -0.5, -1.3, "0.3", "green"), row("server : 443", -2.0, "0.3", "green", w=7.6, h=0.75, hot=["0.3"]), T("4 numbers = one conversation", 0, -3.7, "1.0", 0.56, "amber")]),
  "A thousand people use the same door of a web server. How does it know who's who? |Your browser has a door on its own side, too. A random one, with a high number. |The second tab has another one, and so does your friend. |And they all go to the same door here.",
  "|Your address, your door, the other address, the other door. These four numbers together exist only once. That's why your page never lands on the screen of somebody else.")
END(L, "You've got a door on your side, too.", "Both sides", "have a port")
