"""Reels for Linux 40, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "curl"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx40_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 40, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "404 or 500: whose fault is it?", "HTTP status codes: 2 ok, 3 moved, 4 you, 5 the server.", "404. 500. One is your fault, one is not")
L.scene("a", "Which one is it?", dict(type="stage", acc="amber", items=[*[B(t, 0, 3.6 - i * 1.8, a, (7.8, 1.4, 0.8), c, sub=u, mono=True, h=0.8, hot=[a]) for i, (t, u, a, c) in enumerate([("2..", "here you are", "0.1", "green"), ("3..", "it has moved", "0.2", "blue"), ("4..", "you asked for something wrong", "0.3", "amber"), ("5..", "the server is broken", "1.0", "red")])], T("curl -I https://site.org", 0, -3.7, "1.1", 0.55, "green", mono=True)]),
  "A website shows you a number. Whose fault is it? You only have to look at the first digit. |Two, everything is fine. |Three, the page has moved. |Four, you've asked for something wrong. Perhaps a typing mistake in the address.",
  "|And five, the server has a problem. You can't do anything, only wait. |With curl, and a big I, you see this number for every page, even if the page hides it.")
END(L, "Four is you, five is the server.", "4 = you", "5 = the server")

L = reel(2, "The real download that had a back door", "HandBrake, May 2017: compare the checksum.", "The real address. The wrong file")
L.scene("a", "How can you notice it?", dict(type="stage", acc="red", items=[T("HandBrake, May 2017", 0, 3.9, "0", 0.55, "soft"), B("the real address", 0, 2.6, "0.1", (7.6, 1.1, 0.8), "green", h=0.55), W(0, 2.0, 1.2, "0.1", "red"), B("another file, with a back door", 0, 0.5, "0.1", (8.4, 1.1, 0.8), "red", h=0.46, d=10), row("sha256sum program.dmg", -1.4, "1.0", "blue", h=0.6, hot=["1.0"]), T("not the same number: stop", 0, -2.6, "1.0", 0.58, "red", d=14), T("take the number from a second place", 0, -4.0, "1.1", 0.5, "green")]),
  "People download a video program from the real address, and get a back door with it. How can you notice it? |Attackers had been on one of the download servers. They put another file there.",
  "|So calculate the fingerprint of your file, and compare it with the one from the project. If only one byte is different, the number is a completely different one. |And take the number from a second place. Because whoever can change the file can also change a number that is next to it.")
END(L, "Same number, same file.", "Compare", "the fingerprint")

L = reel(3, "Your download is 162 bytes. Why?", "Follow redirects with curl -L.", "A big program, and the file has 162 bytes?")
L.scene("a", "What did you save?", dict(type="stage", acc="blue", items=[row("curl -O site.org/tool.zip", 3.8, "0", "steel", w=8.8, h=0.52), T("162 bytes", 0, 2.4, "0", 0.95, "red", d=10), B("301 Moved", 0, 0.6, "0.1", (7.6, 1.4, 0.8), "amber", mono=True, sub="it lives somewhere else now", h=0.7, hot=["0.1"]), T("you saved the sign", 0, -0.9, "0.1", 0.6, "amber", d=14), row("curl -LO site.org/tool.zip", -2.4, "1.0", "green", w=8.8, h=0.52, hot=["1.0"]), T("-L = follow the sign", 0, -3.7, "1.0", 0.62, "green", d=10)]),
  "You download a big program, and the file has only one hundred and sixty two bytes. What did you save? |Look into it. It says, moved. The file lives at another address now. You've saved the sign, and not the goal.",
  "|Add a big L. It means, follow the sign, until you're there. A browser does this by itself, so you never notice it. Curl does only what you say.")
END(L, "Small file? Look into it.", "-L follows", "the sign")

L = reel(4, "169.254.169.254: the cloud's secret address", "Cloud metadata address and SSRF, Capital One 2019.", "One address, and a server gives away its keys")
L.scene("a", "How does a stranger get there?", dict(type="stage", acc="violet", items=[row("169.254.169.254", 3.8, "0", "amber", w=7.8, h=0.7), T("only the server itself can reach it", 0, 2.7, "0.1", 0.48, "soft"), T("there it gets its keys", 0, 1.9, "0.1", 0.55, "amber", d=12), B("\"please fetch this page\"", 0, 0.3, "0.2", (8.4, 1.2, 0.8), "red", sub="a visitor, to your program", h=0.48, hot=["0.2"]), T("your server fetches its own keys", 0, -1.2, "1.0", 0.52, "red"), T("... for a stranger", 0, -2.0, "1.0", 0.55, "red", d=12), T("only fetch what you know", 0, -3.6, "1.1", 0.62, "green")]),
  "In many clouds, there's a special address. |Only the server itself can reach it, and there, it gets its keys. So how does a stranger get there? |Some programs fetch a page for a visitor, for example, for a preview. And the visitor gives them exactly this address.",
  "|Now your own server fetches its keys, and shows them to a stranger. A big bank was most probably robbed this way, in twenty nineteen. |So your program must only fetch addresses that you know, never every one.")
END(L, "Your server must not be a messenger.", "Never fetch", "any address")

L = reel(5, "Your website is down. Know it first", "cron + curl -f as a small monitor.", "Your website is down. Your customers know. You don't")
L.scene("a", "How do you know it first?", dict(type="stage", acc="green", items=[T("every 5 minutes: cron", 0, 3.8, "0.1", 0.6, "amber"), row("curl -fsS -m 10 -o /dev/null", 2.5, "0.2", "green", w=8.8, h=0.46, hot=["0.2"]), row("https://shop.example", 1.4, "0.2", "green", w=8.8, h=0.46, d=6), T("-f   404 and 500 are errors", 0, 0.1, "0.3", 0.5, "soft"), T("-m 10   wait 10 seconds at most", 0, -0.7, "0.3", 0.5, "soft", d=14), row("|| send-alarm", -2.4, "1.0", "red", w=7.4, h=0.7, hot=["1.0"]), T("only if something is wrong", 0, -3.6, "1.0", 0.55, "red", d=10)]),
  "Your website is down, and your customers notice it before you. How do you know it first? |Let cron ask every five minutes. |You only need one line with curl. |F means, an error page counts as an error. And M ten, don't wait longer than ten seconds.",
  "|And behind it, two lines. They mean, or else. If curl isn't happy, the alarm is sent. That's a guard that never sleeps, and it costs nothing.")
END(L, "A guard in one line.", "curl + cron", "= your guard")

L = reel(6, "What your browser really sends", "curl -v shows the plain-text request and answer.", "You open a page. What does your browser really say?")
L.scene("a", "What does it send?", dict(type="stage", acc="blue", items=[row("curl -v site.org/news", 3.9, "0.1", "green", w=8.4, h=0.58, hot=["0.1"]), row("> GET /news", 2.2, "0.2", "amber", w=8.4, h=0.55), T("give me this page", 0, 1.4, "0.2", 0.42, "soft", d=6), row("> User-Agent: curl/8.5.0", 0.3, "0.3", "amber", w=8.4, h=0.5), T("that's my name", 0, -0.5, "0.3", 0.42, "soft", d=6), row("< 200 OK", -1.8, "1.0", "green", w=8.4, h=0.55, hot=["1.0"]), row("< Server: nginx", -2.9, "1.0", "green", w=8.4, h=0.55, d=10), T("only text. that's the web", 0, -4.3, "1.1", 0.58, "blue")]),
  "You open a page. What does your browser really send? |Curl with V shows it. |Get me this page. |And that's my name. Just some lines of text!",
  "|And here's the answer. Okay, and often even the name of the program on the server. Attackers read that, too. |That's the whole web. A question, and an answer. All the rest is only colour.")
END(L, "The web is a talk, in plain text.", "Question,", "and answer")
