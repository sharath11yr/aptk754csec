"""Reels for Linux 24, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "password hash"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx24_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 24, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Linux doesn't know your password", "It stores only a hash and compares hashes.", "Linux doesn't know your password. How can it check it?")
L.scene("a", "How can it check it?", dict(type="stage", acc="green", items=[B("your password", 0, 3.8, "0", (7.0, 1.1, 0.8), "blue"), W(0, 3.2, 2.6, "0.1", "amber"), B("hash", 0, 1.9, "0.1", (4.4, 1.2, 0.9), "amber", sub="like a grinder", hot=["0.1"]), W(0, 1.2, 0.6, "0.2", "green"), row("$y$j9T$...FFcX...", -0.1, "0.2", "green", w=7.4, h=0.55), T("=", 0, -1.2, "1.0", 0.9, "amber"), row("/etc/shadow: ...FFcX...", -2.3, "1.0", "violet", w=7.8, h=0.5), T("the same? come in", 0, -3.8, "1.1", 0.65, "green")]),
  "Your password isn't stored anywhere in Linux. So how can it check it? |It puts it through a hash, a machine that grinds everything. |Strange letters come out, and there's no way back.",
  "In the file E T C, shadow, there's the hash from the day when you chose your password. |Linux compares the two. |The same? Come in. And your password is forgotten at once.")
END(L, "Linux keeps the flour, not the grain.", "It keeps the", "hash, not you")

L = reel(2, "575,000 guesses or 7?", "Password hashes are slow on purpose.", "Why your login is slow on purpose")
L.scene("a", "Why so slow?", dict(type="stage", acc="red", items=[T("guesses per second", 0, 4.3, "0", 0.55, "soft"), B("575,000", 0, 2.9, "0.1", (8.6, 1.4, 0.8), "red", sub="SHA-256, a fast hash", hot=["0.1"]), B("about 200", 0, 1.1, "0.2", (6.4, 1.4, 0.8), "amber", sub="sha512crypt, older Linux"), B("about 7", 0, -0.7, "0.3", (4.6, 1.4, 0.8), "green", sub="yescrypt, today", hot=["0.3"]), T("you: 0.15 seconds", 0, -2.5, "1.0", 0.65, "green"), T("a thief: years", 0, -3.6, "1.1", 0.75, "red")]),
  "A thief has stolen a password file, and guesses. How many guesses in one second? I tried it with one core of my machine. |Fast hash, more than half a million. |The older method of Linux, about two hundred. |The new one, about seven. Why so slow?",
  "|You don't notice it at the login. |But whoever has to try billions of words needs years. A thief has faster machines, but for them it's also many thousand times slower. So it's slow on purpose.")
END(L, "For passwords, slow is safe.", "Slow for you:", "years for them")

L = reel(3, "Same password, different hash", "Salt: random letters for every user.", "Same password. Why are the hashes different?")
L.scene("a", "Why are they different?", dict(type="stage", acc="violet", items=[row("asha:  test123", 3.8, "0", "blue", w=7.0, h=0.6), row("ravi:  test123", 2.7, "0", "blue", w=7.0, h=0.6, d=6), row("...mtjCt3Dh...", 1.1, "0.1", "green", w=7.0, h=0.6), row("...hkG6TH/s...", 0.0, "0.1", "green", w=7.0, h=0.6, d=6), T("+ salt", 0, -1.4, "1.0", 0.95, "amber"), T("random letters for every user", 0, -2.5, "1.0", 0.52, "amber", d=10), T("a ready-made list: worthless", 0, -3.8, "1.1", 0.55, "green")]),
  "Asha and Ravi have the same password. But in the file, |their hashes are completely different. Why?",
  "|Before the grinding, Linux adds salt. Random letters, others for every user. |So a thief can't take a ready list with a billion hashes, and just look them up. Every single user has to be attacked alone. Salt isn't secret. It only has to be different.")
END(L, "Salt makes every hash different.", "Salt: another", "for everyone")

L = reel(4, "Check your password without telling it", "Pwned Passwords gets only the first 5 letters of the hash.", "Is your password stolen? Ask without saying it")
L.scene("a", "How does that work?", dict(type="stage", acc="green", items=[row("21BD1 0018A45C4D...", 3.8, "0.1", "amber", w=8.2, h=0.55), B("21BD1", 0, 2.1, "0.2", (5.0, 1.3, 0.8), "green", mono=True, sub="only this is sent", hot=["0.2"]), W(0, 1.4, 0.7, "1.0", "green"), B("Pwned Passwords", 0, -0.1, "1.0", (7.6, 1.3, 0.8), "violet", sub="sends all endings for it"), T("your computer compares at home", 0, -1.8, "1.1", 0.52, "green"), T("found? change it everywhere", 0, -3.4, "1.2", 0.6, "red")]),
  "Is your password in a stolen list? You can ask a service, and never tell it the password. How does that work? |Your computer makes a hash, |and sends only the first five letters.",
  "|The service answers with all endings that it knows for these five letters. |Your own computer looks if yours is in there. Nobody else learns it. |Is it found? Then change it, everywhere where you use it.")
END(L, "Ask with a small piece, compare at home.", "Only 5 letters", "leave home")

L = reel(5, "The website that sends you your old password", "If a site can send your password, it stored it in a wrong way.", "'Here is your old password.' Run!")
L.scene("a", "What is wrong here?", dict(type="stage", acc="red", items=[B("Forgot password?", 0, 3.8, "0", (7.8, 1.2, 0.8), "steel"), B("your password is: sunflower7", 0, 2.2, "0.1", (8.6, 1.2, 0.8), "red", h=0.5, hot=["0.1"]), T("a hash has no way back", 0, 0.4, "1.0", 0.6, "amber"), T("so they stored the password itself", 0, -0.7, "1.1", 0.5, "red"), B("choose a new one", 0, -2.6, "1.2", (7.8, 1.3, 0.8), "green", sub="this is how it is done right", hot=["1.2"])]),
  "You've forgotten your password for a website, and they send you an e-mail. |Here it is, your old password. Friendly, isn't it? What's wrong here?",
  "|From a hash, nobody can get the password back. So if they can send it, |they stored the password itself. If somebody robs them, everything is open. |A good website only lets you choose a new one. Leave, and never use this password again.")
END(L, "Whoever can send it has stored it wrong.", "They can send it?", "Leave")

L = reel(6, "Long beats complicated", "Four random words are stronger and easier than a short password with signs.", "P@ss1! or four words. Which is stronger?")
L.scene("a", "Which one is stronger?", dict(type="stage", acc="amber", items=[row("P@ss1!", 3.6, "0", "red", w=7.0, h=0.8), row("river-lamp-cactus-train", 1.9, "0", "green", w=8.6, h=0.54, d=8), T("6 signs, a known trick", 0, 0.2, "1.0", 0.58, "red"), T("23 signs, random words", 0, -0.9, "1.1", 0.58, "green"), T("every letter more makes it", 0, -2.4, "1.2", 0.52, "amber"), T("many times harder", 0, -3.2, "1.2", 0.62, "amber")]),
  "One is short, with strange signs. The other one is four simple words. Which one is stronger?",
  "|The short one uses tricks that every guessing program knows. |The long one has twenty three signs, and the words are chosen by chance. |Every letter more makes guessing many times harder. And you can remember it. But take your own words, not these!")
END(L, "Length beats strange signs.", "Long beats", "complicated")
