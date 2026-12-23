"""Reels for Linux 37, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "ip address"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx37_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 37, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "The internet is broken? 4 commands", "ip addr, ping the router, ping a number, ping a name.", "No internet! Find the broken place in 1 minute")
L.scene("a", "Where is it broken?", dict(type="stage", acc="green", items=[*[row(t, 3.9 - i * 1.85, a, c, w=8.0, h=0.58, hot=[a]) for i, (t, a, c) in enumerate([("ip addr", "0.1", "blue"), ("ping 192.168.1.1", "0.2", "green"), ("ping 1.1.1.1", "1.0", "amber"), ("ping example.com", "1.1", "violet")])], *[T(t, 0, 3.0 - i * 1.85, a, 0.46, c, d=8) for i, (t, a, c) in enumerate([("no address? cable or router", "0.1", "blue"), ("no answer? your own network", "0.2", "green"), ("no? the provider's line", "1.0", "amber"), ("only this fails? DNS", "1.1", "violet")])], T("from near to far", 0, -4.2, "1.2", 0.62, "soft")]),
  "No internet! Where's it broken? Go from near to far. |Do you have an address? If not, it's the cable, or the router. |Does your router answer? Perhaps it has another number, I P route shows it.",
  "|Does a computer outside answer, by its number? If not, it's the line of your provider. |And only the name fails? Then it's D N S, the translation of names. |One minute, and you know whom to call.")
END(L, "Near, router, world, name.", "From near", "to far")

L = reel(2, "Why your friend has the same IP address", "Private ranges and the router's own public address.", "192.168.1.20. Your friend has it, too!")
L.scene("a", "How can that work?", dict(type="stage", acc="violet", items=[row("192.168.1.20", 3.8, "0", "blue", x=-2.25, w=4.2, h=0.46), row("192.168.1.20", 3.8, "0", "amber", x=2.25, w=4.2, h=0.46), T("you", -2.25, 2.8, "0", 0.45, "soft"), T("your friend", 2.25, 2.8, "0", 0.45, "soft"), T("private: only for inside", 0, 1.8, "0.1", 0.58, "violet"), B("router", -2.25, 0.3, "1.0", (4.2, 1.2, 0.8), "blue", h=0.5), B("router", 2.25, 0.3, "1.0", (4.2, 1.2, 0.8), "amber", h=0.5), row("203.0.113.5", -1.3, "1.1", "green", x=-2.25, w=4.2, h=0.46, hot=["1.1"]), row("198.51.100.7", -1.3, "1.1", "green", x=2.25, w=4.2, h=0.46, hot=["1.1"]), T("the world sees only this", 0, -2.8, "1.1", 0.56, "green", d=12)]),
  "Your friend has the same address as you, and nothing goes wrong. How can that work? |Some addresses are private. Everybody may use them at home, and in the internet, nobody knows them.",
  "|Your router takes your packet, |and writes its own address on it. Only this one is different, and only this one is seen by the world. So your whole family looks like one computer from outside.")
END(L, "Private inside, one address outside.", "Private inside,", "public outside")

L = reel(3, "What is ttl=52 in a ping?", "TTL counts down at every router and stops lost packets.", "ttl=52. What does this number mean?")
L.scene("a", "What is it counting?", dict(type="stage", acc="red", items=[*[B(t, 0, 3.8 - i * 1.35, "0.1", (6.4, 1.05, 0.8), c, mono=True, h=0.55, d=i * 14) for i, (t, c) in enumerate([("64   start", "blue"), ("63   router 1", "steel"), ("62   router 2", "steel"), ("...", "steel"), ("52   you", "green")])], T("64 - 52 = 12 routers", 0, -3.0, "1.0", 0.72, "amber"), T("0: thrown away", 0, -4.1, "1.1", 0.6, "red")]),
  "Every answer to a ping has this small number. What is it counting? |It often starts at sixty four. And every router on the way takes one away.",
  "|So with fifty two, there were probably twelve routers between you. |And if it ever gets to zero, the packet is thrown away. Without this, a packet that has lost its way could run in a circle for ever.")
END(L, "It's the life of a packet.", "TTL =", "steps left to live")

L = reel(4, "No answer to ping. Is the server dead?", "A firewall can drop ping while the service works.", "ping: no answer. Is the server dead?")
L.scene("a", "Is it dead?", dict(type="stage", acc="amber", items=[row("$ ping server", 3.8, "0", "steel", h=0.65), T("...  silence", 0, 2.7, "0", 0.55, "soft"), dict(k="block", t="", pos=[0, 1.4, 0], size=[7.6, 0.6, 0.9], color="red", at="0.1"), T("firewall", 0, 1.4, "0.1", 0.45, z=0.8), B("web server", 0, -0.2, "0.2", (7.2, 1.3, 0.8), "green", sub="works very well", hot=["0.2"]), T("ask the service, not the machine", 0, -1.9, "1.0", 0.52, "amber"), row("curl -I https://server", -3.2, "1.0", "green", w=8.8, h=0.52, d=12, hot=["1.0"])]),
  "You ping a server, and nothing comes back. Is it dead? |Perhaps a firewall throws your question away. |And behind it, the web server works very well, for thousands of people. In many clouds, that's normal.",
  "|So don't ask the machine, ask the service. Curl with a big I only asks for the first lines of a website. If there's an answer, everything is fine.")
END(L, "Silence isn't proof.", "No ping", "isn't dead")

L = reel(5, "Why Facebook disappeared for 6 hours", "4 Oct 2021: routes withdrawn, name servers unreachable.", "Facebook gone for 6 hours. No attack")
L.scene("a", "What happened?", dict(type="stage", acc="blue", items=[B("their servers: fine", 0, 3.7, "0.1", (8.0, 1.2, 0.8), "green", h=0.55), B("the way to them: gone", 0, 1.9, "0.2", (8.0, 1.2, 0.8), "red", h=0.55, hot=["0.2"]), B("the name servers: unreachable", 0, 0.1, "0.3", (8.4, 1.2, 0.8), "red", h=0.46), T("facebook.com = ?", 0, -1.6, "1.0", 0.8, "amber", mono=True), T("Instagram, WhatsApp, too", 0, -2.8, "1.0", 0.52, "soft", d=12), T("a mistake during work", 0, -4.0, "1.1", 0.6, "red")]),
  "October, twenty twenty one. Facebook is gone, for about six hours. What happened? |Their servers were fine. |But their routers told the world, there's no way to us any more. |So even the name servers couldn't be reached.",
  "|And nobody in the world could translate the name Facebook into a number. Instagram and WhatsApp were gone, too. |It wasn't an attack. It was a mistake during work on their own network.")
END(L, "Down can also mean, no way to it.", "The server was fine.", "The way was gone")

L = reel(6, "Your game has 80 ms. Physics says no", "Light in fibre needs time; servers near you help.", "Ping 80. Can you get it to 5?")
L.scene("a", "Can you make it faster?", dict(type="stage", acc="violet", items=[B("you", -3.0, 3.6, "0", (2.6, 1.2, 0.8), "blue", h=0.55), B("server", 3.0, 3.6, "0", (2.6, 1.2, 0.8), "green", h=0.55), T("6,000 km", 0, 2.3, "0.1", 0.75, "amber"), T("light in glass: 200,000 km per second", 0, 1.1, "0.1", 0.43, "soft", d=12), T("there: 30 ms", 0, -0.1, "0.2", 0.65, "blue"), T("back: 30 ms", 0, -1.1, "0.2", 0.65, "green", d=12), T("never under 60", 0, -2.5, "1.0", 0.85, "red"), T("take a server near you", 0, -4.0, "1.1", 0.62, "green")]),
  "Your game says, ping eighty. Can you make it faster? |The server is six thousand kilometers away. Light in a glass cable makes about two hundred thousand kilometers in a second. |So it needs thirty milliseconds there, and thirty back.",
  "|Under sixty, nobody can go. Not with a new router, not with the most expensive line. |The only way is a server that's nearer. That's why games ask for your region, and why big websites have copies near you.")
END(L, "You can't be faster than light.", "Nearer beats", "faster")
