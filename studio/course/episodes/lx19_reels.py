"""Reels for Linux 19, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "grep command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx19_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 19, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, **k: B(t, 0, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "One line in a million, in 0.09 seconds", "grep reads line by line and prints only what fits.", "1 line in 1,000,000. Found in 0.09 seconds")
L.scene("a", "How does it find it?", dict(type="stage", acc="green", items=[*[row(t, 4.0 - i * 1.1, "0", c, d=i * 5, hot=["0.1"] if c == "green" else []) for i, (t, c) in enumerate([("GET /page/12  200", "steel"), ("GET /page/801 200", "steel"), ("needle here", "green"), ("GET /page/77  200", "steel")])], B("grep needle big.log", 0, -0.7, "0.1", (8.4, 1.2, 0.8), "green", mono=True, h=0.58), T("is the word in this line?", 0, -2.2, "1.0", 0.56, "amber"), T("yes: print.  no: next one", 0, -3.2, "1.1", 0.56), T("12 days for you, 0.09 s for grep", 0, -4.3, "1.2", 0.48, "soft")]),
  "A log with more than a million lines, and you need only one of them. |Grep finds it in less than a tenth of a second. How?",
  "It takes one line, |and asks, is the word in it? |Yes, print it. No, forget it, and take the next. |If you read one line every second, you'd need nearly twelve days.")
END(L, "First what, then where. Grep does the rest.", "grep  what", "where")

L = reel(2, "The word that scared the internet", "Log4Shell: defenders searched their logs for jndi.", "In 2021, everybody searched for this word")
L.scene("a", "What did they look for?", dict(type="stage", acc="red", items=[B("Log4Shell", 0, 4.0, "0", (7.4, 1.3, 0.8), "red", sub="December 2021"), row("${jndi:ldap://...}", 2.3, "0.1", "amber", hot=["0.1"]), B("grep -ri jndi /var/log", 0, 0.6, "0.2", (8.6, 1.2, 0.8), "green", mono=True, h=0.54, hot=["0.2"]), row("${${lower:j}ndi:", -1.4, "1.0", "red"), T("the same, but hidden", 0, -2.4, "1.0", 0.55, "red", d=10), T("no hit is not a proof", 0, -3.9, "1.1", 0.65, "amber")]),
  "December twenty twenty one. A library in countless Java programs has a terrible hole. |One line of text with the letters J N D I is enough. So defenders everywhere ask, |is this word in our logs?",
  "But attackers wrote it |in pieces, and the simple search didn't see it. |So a hit means, somebody tried. But no hit is not a proof that you're safe.")
END(L, "Nothing found doesn't mean that nothing happened.", "No hit is", "no proof")

L = reel(3, "Find the forgotten password in your code", "grep -rn finds keys and passwords in your own project.", "Is there a password in your code?")
L.scene("a", "How do you find it?", dict(type="stage", acc="amber", items=[T("23.8 million", 0, 4.2, "0.1", 1.0, "red"), T("new secrets in public code, 2024", 0, 3.2, "0.1", 0.48, "soft", d=8), B('grep -rn "API_KEY" .', 0, 1.5, "1.0", (8.6, 1.3, 0.8), "green", mono=True, h=0.55, hot=["1.0"]), row('config.py:12: API_KEY=...', -0.2, "1.1", "amber"), T("already public?", 0, -2.1, "1.2", 0.65, "red"), T("make a new key", 0, -3.2, "1.2", 0.8, "green", d=12)]),
  "Programmers forget passwords and keys in their code. |In one year, nearly twenty four million new ones were found in public code. How do you find yours, before somebody else does?",
  "In the folder of your project, |type this. R for all files, N for the line number. |In a second, you see where it is. |Was it public already? Then make a new key. Deleting the line isn't enough.")
END(L, "Search your own code, before others do it.", "Search yours", "before they do")

L = reel(4, "The pattern for an IP address", "Three times digits and a dot, then digits again.", "This is not a cat on a keyboard")
L.scene("a", "What does it say?", dict(type="stage", acc="violet", items=[B("([0-9]+\\.){3}[0-9]+", 0, 3.8, "0", (8.8, 1.3, 0.8), "steel", mono=True, h=0.6), *[B(t, 0, 2.0 - i * 1.5, a, (7.4, 1.2, 0.8), c, mono=True, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("[0-9]+", "one digit, or more", "0.1", "blue"), ("\\.", "really a dot", "0.2", "amber"), ("{3}", "all this three times", "0.3", "violet")])], T("... and digits once more", 0, -2.4, "1.0", 0.55), T("203.0.113.7", 0, -3.8, "1.1", 0.95, "green", mono=True)]),
  "It looks as if a cat walked over the keyboard. But it says something very clear. |Digits, one or more. |Then a dot, a real one. |And this three times.",
  "|Then digits once more. What looks like that? |An IP address! With this pattern, grep cuts all addresses out of a log.")
END(L, "A pattern only says what something looks like.", "Say what it", "looks like")

L = reel(5, "The star that does something else", "In the shell * means anything, in grep it repeats the character before it.", "* means two different things in Linux")
L.scene("a", "What is the difference?", dict(type="stage", acc="blue", items=[B("ls a*", 0, 3.4, "0.1", (7.4, 1.4, 0.8), "blue", mono=True, sub="shell: a, then anything", hot=["0.1"]), B('grep "a*"', 0, 1.3, "0.2", (7.4, 1.4, 0.8), "red", mono=True, sub="a, as often as you like, or never", hot=["0.2"]), B('grep "a.*"', 0, -1.2, "1.0", (7.4, 1.4, 0.8), "green", mono=True, sub="a, then anything", hot=["1.0"]), T('and always "quotes"', 0, -3.0, "1.1", 0.65, "amber")]),
  "One star, two meanings. |In the shell, it means anything. |But in a grep pattern, it means, the letter before it, as often as you like, or never. So this one fits every line!",
  "|For anything, you write dot, star. A dot is any character, and the star repeats it. |And put the pattern in quotation marks, so that the shell doesn't touch it.")
END(L, "Shell, star. Grep, dot star.", "shell:  *", "grep:  .*")

L = reel(6, "Build an alarm with two commands", "tail -f and grep filter a live log.", "An alarm system from two commands")
L.scene("a", "How does it work?", dict(type="stage", acc="blue", items=[B("tail -f auth.log", 0, 3.8, "0.1", (8.0, 1.2, 0.8), "blue", mono=True, sub="every new line"), W(0, 3.1, 2.5, "0.2", "amber"), B('grep "Accepted"', 0, 1.8, "0.2", (8.0, 1.2, 0.8), "green", mono=True, sub="only logins that worked", hot=["0.2"]), row("Accepted ... asha   09:01", -0.2, "1.0", "green", h=0.46), row("Accepted ... backup 03:12", -1.5, "1.1", "red", h=0.46, hot=["1.1"]), T("why is backup here at night?", 0, -3.0, "1.1", 0.55, "red", d=14)]),
  "Can you build an alarm for your own server with two commands? |Tail with F shows every new line of the login diary. |And grep only lets the logins through that worked.",
  "|Asha at nine in the morning, that's normal. |But the account backup, at three in the night? Look at that now! Big security systems work with the same idea.")
END(L, "A live log and a good pattern make an alarm.", "Live log +", "pattern = alarm")
