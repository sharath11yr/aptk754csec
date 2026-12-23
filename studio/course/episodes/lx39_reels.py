"""Reels for Linux 39, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "ssh keys"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx39_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 39, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Log in without ever sending a password", "SSH keys: sign something for this visit, never send the key.", "Prove who you are, and never say your secret")
L.scene("a", "How is that possible?", dict(type="stage", acc="green", items=[B("private key", -2.25, 3.6, "0.1", (4.2, 1.4, 0.8), "red", sub="stays with you", h=0.5, hot=["0.1"]), B("public key", 2.25, 3.6, "0.2", (4.2, 1.4, 0.8), "green", sub="on the server", h=0.5, hot=["0.2"]), B("this visit, signed", 0, 1.5, "1.0", (7.8, 1.2, 0.8), "amber", h=0.55, hot=["1.0"]), W(0, 0.8, -0.1, "1.1", "green"), T("it fits: come in", 0, -0.9, "1.1", 0.7, "green"), T("the key was never sent", 0, -2.6, "1.2", 0.68, "red")]),
  "You can log in on a server without sending a password. How is that possible? You've got two files that belong together. |The private one is like a key. It stays on your laptop. |The public one is like a lock. It hangs on the server, and everybody may see it.",
  "|At the login, your laptop signs something that's only for this visit. |The server checks the signature with the lock. It fits, come in. |The key itself was never sent. So nobody can steal it on the way.")
END(L, "Signed, not sent.", "Signed,", "not sent")

L = reel(2, "You always type yes here. Don't", "The SSH fingerprint question on the first connection.", "Are you sure you want to continue? Everybody types yes")
L.scene("a", "What does it ask you?", dict(type="stage", acc="amber", items=[T("authenticity of host can't be established", 0, 3.9, "0", 0.41, "soft"), B("I don't know this server", 0, 2.4, "0.1", (8.0, 1.2, 0.8), "amber", h=0.52, hot=["0.1"]), B("SHA256:mQ4rT8wz...", 0, 0.6, "0.2", (8.0, 1.3, 0.8), "blue", mono=True, sub="its fingerprint", h=0.52, hot=["0.2"]), T("compare it", 0, -1.0, "1.0", 0.8, "green"), T("with your provider's page", 0, -1.9, "1.0", 0.5, "soft", d=12), T("then it is remembered", 0, -3.6, "1.1", 0.6, "green")]),
  "On your first visit to a server, S S H asks you something, and everybody types yes. What does it really ask? |It says, I've never seen this server. |This is its fingerprint. Is it the right one, or is somebody in the middle?",
  "|Compare it with the one from your provider, or from the person who built the server. |After your yes, it's remembered. And if it's different one day, you get a loud warning. So only this first time depends on you.")
END(L, "Compare once, then it checks by itself.", "Compare first,", "then yes")

L = reel(3, "Password changed. They still get in", "A stranger's line in authorized_keys.", "You changed the password. The attacker is still in")
L.scene("a", "How do they get in?", dict(type="stage", acc="red", items=[row("~/.ssh/authorized_keys", 3.8, "0.1", "blue", w=8.6, h=0.55, hot=["0.1"]), B("... asha@laptop", 0, 2.0, "0.2", (8.2, 1.2, 0.8), "green", mono=True, h=0.55, sub="your own key"), B("... root@kali", 0, 0.2, "0.3", (8.2, 1.2, 0.8), "red", mono=True, h=0.55, sub="who is that?", hot=["0.3"]), T("a key needs no password", 0, -1.5, "1.0", 0.6, "red"), T("check it for every user", 0, -3.0, "1.1", 0.62, "green"), T("root, too", 0, -3.9, "1.1", 0.52, "green", d=10)]),
  "After a break-in, you change the password. And the next night, they're back. How do they get in? |Look into this file. Every line in it is one way into your account. |This one's yours. |And this one? Nobody knows it.",
  "|The attacker has added a key of their own. For that, they don't need your password any more. |So after a break-in, look into this file for every user, and for root, too. Every line must belong to somebody you know.")
END(L, "One line is one more way in.", "Every line", "is a way in")

L = reel(4, "This SSH warning scared the world", "GitHub changed its RSA host key in March 2023.", "REMOTE HOST IDENTIFICATION HAS CHANGED!")
L.scene("a", "Attack, or not?", dict(type="stage", acc="red", items=[T("24 March 2023", 0, 3.9, "0", 0.65, "soft"), B("the fingerprint is different", 0, 2.5, "0.1", (8.4, 1.2, 0.8), "red", h=0.5, hot=["0.1"]), T("somebody in the middle?", 0, 1.1, "0.2", 0.58, "red"), T("or a new key?", 0, 0.2, "0.2", 0.58, "amber", d=12), B("GitHub: we changed it", 0, -1.4, "1.0", (8.4, 1.2, 0.8), "green", h=0.52, sub="the old one was public for a short time"), T("1  read the official page", 0, -3.0, "1.1", 0.52, "green"), T("2  only then remove the old key", 0, -3.9, "1.1", 0.52, "green", d=16)]),
  "One morning, developers all over the world see this warning. Attack, or not? |It says, this isn't the same server as yesterday. |That can be somebody in the middle, or it's really a new key.",
  "|This time, it was GitHub itself. Their old private key had been visible in public by mistake, so they changed it at once. |So if you see it, first read the official page, or ask the administrator. Only then, remove the old key.")
END(L, "First ask why, then remove it.", "First ask why,", "then remove it")

L = reel(5, "Your key file is refused? Type 600", "SSH ignores a private key others can read: chmod 600.", "Your key is right. ssh still says no")
L.scene("a", "What is wrong with it?", dict(type="stage", acc="amber", items=[T("permissions are too open", 0, 3.8, "0", 0.62, "red", mono=True), row("-rw-r--r--   id_ed25519", 2.2, "0.1", "red", w=8.6, h=0.55, hot=["0.1"]), T("everybody can read your key", 0, 1.1, "0.1", 0.55, "red", d=12), row("chmod 600 id_ed25519", -0.7, "1.0", "green", w=8.6, h=0.6, hot=["1.0"]), row("-rw-------   id_ed25519", -2.1, "1.1", "green", w=8.6, h=0.55), T("only you", 0, -3.5, "1.1", 0.75, "green", d=10)]),
  "You have the right key, and S S H doesn't want it. Permissions are too open. What's wrong with it? |Look at the R's. Everybody on this machine can read your key, and copy it. S S H finds that so dangerous that it refuses to use it.",
  "|So type C H mod, six hundred. |Now only you can read and write this file, and the login works. It isn't an error, it's protection.")
END(L, "Your key is only for you.", "chmod 600", "for your key")

L = reel(6, "How servers stop password robots", "PasswordAuthentication no: nothing left to guess.", "Robots guess your password, day and night. Stop them")
L.scene("a", "How do you stop them all?", dict(type="stage", acc="green", items=[T("root / 123456", 0, 3.9, "0", 0.6, "red", mono=True), T("root / admin", 0, 3.1, "0", 0.6, "red", mono=True, d=8), T("/etc/ssh/sshd_config", 0, 1.8, "0.1", 0.5, "soft", mono=True), row("PasswordAuthentication no", 0.6, "0.1", "green", w=8.8, h=0.52, hot=["0.1"]), row("PermitRootLogin no", -0.7, "0.2", "green", w=8.8, h=0.52, hot=["0.2"]), T("nothing left to guess", 0, -2.1, "0.3", 0.65, "green"), T("test in a second window", 0, -3.4, "1.0", 0.62, "amber"), T("before you close the first", 0, -4.2, "1.0", 0.5, "amber", d=10)]),
  "Robots guess passwords on every server in the internet, day and night. How do you stop them all? |With this line. No passwords at all, only keys. |And no login for root. |Now there's nothing left to guess.",
  "|But careful. First, your key must work. Keep this window open, and test the login in a second one. Otherwise, you've locked yourself out, and that happens to many people.")
END(L, "Keys only, and test it before you close.", "Keys only,", "but test first")
