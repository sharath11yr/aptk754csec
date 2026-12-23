"""Linux 39 - SSH and keys."""
from lesson import Lesson
L = Lesson(__file__, "lx39", "SSH and keys", dict(
  title="SSH Keys Explained: Log In Without Ever Sending a Password | Linux for Cyber Security 39",
  playlist="Linux for Cyber Security",
  description="""You work on a computer that is 6,000 km away, as if you were sitting in front of it. Everything goes through networks of strangers. How can that be safe? And how can you prove who you are, without ever sending your secret?

In this lesson:
- Why SSH was invented in 1995
- What happens in the first second: the secret tunnel
- The fingerprint: is it really your server?
- The key pair: a lock that everybody may see
- ssh-keygen, ssh-copy-id, and the login without a password
- scp: copy files through the same tunnel
- Real applications: the day when GitHub changed its key, a stranger's line in authorized_keys, and why cloud servers don't want passwords
- Four common doubts, and three practice questions

Commands in this lesson: ssh asha@server, ssh-keygen -t ed25519, ssh-copy-id, ssh-keygen -R, scp, chmod 600

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["LOG IN WITHOUT", "A PASSWORD"], items=[dict(k="block", t="private key", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="public key", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'ssh', 'ssh keys', 'ssh-keygen', 'ed25519', 'authorized_keys', 'known_hosts', 'linux for beginners', 'learn linux', 'cyber security course']))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=k.pop("p", P), at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)



clean = lambda f: (lambda *a, **k: f(*a, **{x: y for x, y in k.items() if y is not None}))
T, B, G = clean(T), clean(B), clean(G)
row = lambda t, y, at="0", c="steel", x=0, w=11, h=0.42, **k: B(t, x, y, at, (w, 0.8, 0.6), c, mono=True, h=h, **k)
def go(x0, x1, y, at="0", c="amber", **k): return W([[x0, y, 0], [(x0 + x1) / 2, y + 0.12, 0.1], [x1, y, 0]], at, c, **k)




L.scene("hook", "", dict(type="stage", acc="green", items=[
    dict(k="laptop", pos=[-6.0, 1.9, 0], s=0.6, at="0", title="Terminal", fs=70, lines=[line("asha@web1:~$", "0", color="green")]), *[B("?", -1.6 + i * 1.7, 2.4, "0.1", (1.2, 1.2, 0.8), "steel", d=i * 6) for i in range(3)], T("networks of strangers", 0.1, 1.2, "0.1", 0.45, "soft"), dict(k="rack", pos=[6.4, 1.6, 0], at="0", s=0.7), T("prove who you are", 0, -0.4, "0.2", 0.8, "amber"), T("without sending your secret", 0, -1.6, "0.2", 0.6, "red", d=14)]),
  "Your server is six thousand kilometers away. But you type a command, and it's as if you were sitting in front of it. |Every letter goes through networks that belong to strangers. |And you can prove to the server who you are, without ever sending your secret!",
  "How can you prove that you know something, and never say it? That sounds impossible. In ten minutes, you'll understand it.")
L.scene("title", "", dict(type="title", text="SSH and keys", n=39, at="0.1"),
  "Lesson thirty nine. |S S H, and keys.")
L.scene("history", "Why SSH was invented", dict(type="stage", acc="red", items=[
    T("before: telnet", -5.4, 3.3, "0", 0.7, "soft"), B("password: mango7", -4.4, 2.0, "0.1", (6.0, 1.1, 0.9), "red", mono=True, sub="readable for everybody on the way", h=0.5), go(-1.2, 0.8, 2.0, "0.1", "red"), B("a listener", 3.4, 2.0, "0.2", (4.4, 1.1, 0.9), "red", h=0.5), T("Finland, 1995", -5.0, 0.0, "0.3", 0.65, "amber"), T("passwords stolen at a university, one of them his", 2.6, 0.0, "0.3", 0.45, "soft"), B("secure shell", 0, -1.6, "1.0", (7.0, 1.1, 0.9), "green", sub="Tatu Ylonen", hot=["1.0"])]),
  "In earlier times, people used telnet for this. |The password went over the line as normal text. |Whoever listened on the way could read it. |In nineteen ninety five, somebody did this at a university in Finland, and collected the passwords of the people there.",
  "|A researcher there, Tatu Ylonen, was one of the victims. So he wrote Secure Shell. In the same year, he gave it away for free, and people in dozens of countries used it. Today, it's on nearly every server.")
L.scene("tunnel", "The first second: a secret tunnel", dict(type="stage", acc="blue", items=[
    B("you", -6.4, 2.7, "0", (3.2, 1.4, 0.9), "blue"), B("server", 6.4, 2.7, "0", (3.2, 1.4, 0.9), "green"), dict(k="block", t="", pos=[0, 2.7, 0], size=[8.8, 1.1, 0.8], color="violet", at="0.2"), T("x9#fK2..q!7", 0, 2.7, "0.2", 0.6, "violet", z=0.8, mono=True, d=10), T("1  a fresh key, only for this visit", 0, 1.1, "0.1", 0.55, "blue"), T("2  from now on: everything encrypted", 0, 0.2, "0.2", 0.55, "violet"), T("3  only now: who are you?", 0, -0.7, "1.0", 0.55, "amber"), B("$ ssh asha@192.168.1.20", 0, -2.0, "1.1", (9.0, 1.0, 0.9), "green", mono=True, h=0.5)]),
  "What happens when you connect? |First, both sides agree on a fresh key, only for this visit. They do it so cleverly that a listener can't calculate it. |From now on, everything is encrypted. A listener sees only noise.",
  ("|And only now, in the safe tunnel, the server asks, who are you? |The command is short. S S H, the user there, at, and the address.", "First the tunnel, then the login"))
L.scene("host", "Is it really your server?", dict(type="stage", acc="amber", items=[
    lap([cmd("ssh asha@web1", "0", p="$"), line("The authenticity of host 'web1'", "0.1"), line("can't be established.", "0.1", d=4), line("ED25519 key fingerprint is", "0.2"), line("SHA256:mQ4rT8wz...", "0.2", d=6, color="amber", hl="0.2"), line("continue (yes/no)?", "0.3", color="red", hl="0.3")], x=-3.0, s=1.25, fs=48), T("the server's", 6.2, 2.4, "0.2", 0.5, "amber"), T("fingerprint", 6.2, 1.7, "0.2", 0.5, "amber"), T("~/.ssh/known_hosts", 6.0, 0.1, "1.0", 0.36, "green", mono=True), T("remembered for ever", 6.0, -0.6, "1.0", 0.42, "soft", d=10)]),
  "On the first visit, you see this, and everybody types yes without reading. |It says, I don't know this server. |This is its fingerprint. |Do you want to trust it? The good way is to compare it with the one from your provider, or from the person who built the server.",
  ("|If you say yes, your computer remembers it. And from then on, it compares by itself, on every visit. If somebody else sits in the middle one day, the fingerprint is different, and you get a loud warning.", "Known once, checked every time"))
L.scene("pair", "The key pair", dict(type="stage", acc="green", items=[
    B("$ ssh-keygen -t ed25519", 0, 3.5, "0.1", (9.4, 1.0, 0.9), "blue", mono=True, h=0.5), B("id_ed25519", -4.4, 1.7, "0.2", (6.0, 1.5, 0.9), "red", mono=True, sub="private: the key. never leaves you", hot=["0.2"]), B("id_ed25519.pub", 4.4, 1.7, "0.3", (6.0, 1.5, 0.9), "green", mono=True, sub="public: the lock. for everybody", hot=["0.3"]), T("you may hang your lock on any door", 0, 0.0, "1.0", 0.6, "green"), T("only your key opens it", 0, -1.0, "1.0", 0.6, "red", d=14), T("+ a password on the key itself", 0, -2.1, "1.1", 0.48, "amber")]),
  "Now to you. |With this command, you make two files that belong together. |The first one is private. It's the key. It never leaves your laptop, not by mail, not in a chat. |The second one ends with pub, public. It's like a lock, and everybody may see it.",
  "|You can hang your lock on a hundred servers. Only your key opens it. And nobody can build the key by looking at the lock. |The program also asks for a password for the key. Take one. Then a stolen file alone is worthless.")
L.scene("proof", "Prove it, without saying it", dict(type="stage", acc="violet", items=[
    B("$ ssh-copy-id asha@web1", -3.4, 3.4, "0", (9.0, 1.0, 0.9), "green", mono=True, sub="hangs your lock on the server", h=0.46), B("you", -6.4, 0.9, "0", (3.2, 1.5, 0.9), "blue", sub="private key"), B("server", 6.4, 0.9, "0", (3.4, 1.5, 0.9), "green", sub="authorized_keys"), go(-4.6, 4.5, 1.5, "0.1", "amber"), T("this visit, signed", 0, 2.1, "0.1", 0.55, "amber"), T("signature fits the lock: come in", 0, -0.2, "0.2", 0.6, "green"), T("the key itself was never sent", 0, -1.6, "1.0", 0.7, "red")]),
  "First, you hang your lock on the server, once, with this command. It lands in a file there, authorized keys. |At the login, your laptop signs something that exists only for this one visit. You can only do it with the private key. |The server checks it with your lock. It fits, come in!",
  ("|And the key itself was never sent. Even a wrong server can't steal it. And tomorrow, this signature is worthless, because tomorrow, it's another visit. That's the big difference to a password.", "Signed, not sent"))
L.scene("scp", "Files, through the same tunnel", dict(type="stage", acc="blue", items=[
    row("$ scp report.pdf asha@web1:/home/asha/", 3.1, "0", "green", w=13.4, h=0.52, hot=["0"]), T("there", 3.8, 2.1, "0", 0.45, "soft"), row("$ scp asha@web1:/var/log/syslog .", 0.9, "0.1", "blue", w=13.4, h=0.52, hot=["0.1"]), T("and back:  the point = here", 2.0, -0.1, "0.1", 0.45, "soft"), row('$ ssh asha@web1 "df -h"', -1.5, "1.0", "amber", w=13.4, h=0.52, hot=["1.0"])]),
  "And how do you bring a file there? S C P. It works like C P, but one side has a server in front, and then a colon. |And the other way round, to get a file from there. The point is, here.",
  ("|You can also send only one command, get the answer, and you're back at home. With a loop, you can ask fifty servers that way, how full are your disks? That comes in lesson forty three.", "scp from to.   server:path"))

L.scene("app1", "Real application 1: the day GitHub changed its key", dict(type="stage", acc="red", items=[
    T("24 March 2023", -5.4, 3.3, "0", 0.6, "soft"), row("WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!", 2.2, "0", "red", w=15, h=0.46, hot=["0"]), T("an attack?  or a new key?", 0, 0.9, "0.1", 0.7, "amber"), T("GitHub's private RSA key was public for a short time", 0, -0.2, "0.2", 0.5, "red"), row("$ ssh-keygen -R github.com", -1.6, "1.1", "green", w=9.6, h=0.52)]),
  "Application one. March, twenty twenty three. Developers all over the world see this warning, in capital letters. |Is somebody in the middle? Or is there a new key? |This time, it was GitHub itself. One of its own private keys had been visible in public by mistake, for a short time. So they changed it at once.",
  ("What did the careful people do? They didn't delete the line at once. They looked at the official page of GitHub, and compared the new fingerprint. |Only then, they removed the old one with this command. So the warning isn't a disturbance. It's the moment for which it was built.", "First ask why. Then remove the old key"))
L.scene("app2", "Real application 2: a stranger's lock on your door", dict(type="stage", acc="violet", items=[
    row("$ cat ~/.ssh/authorized_keys", 3.3, "0.1", "green", w=10.4, h=0.52), row("ssh-ed25519 AAAAC3Nz...  asha@laptop", 2.0, "0.2", "steel", w=13, h=0.5), row("ssh-rsa AAAAB3Nz...  root@kali", 0.8, "0.3", "red", w=13, h=0.5, hot=["0.3"]), T("password changed: they still get in", 0, -0.5, "1.0", 0.6, "red"), T("check this file for every user, root too", 0, -1.6, "1.1", 0.55, "amber")]),
  "Application two. Somebody has broken into a server. They want to come back tomorrow. What do they do? |They add one line to this file. |Here's your own lock. |And here's another one. Nobody knows it!",
  ("|Now you change your password, and feel safe. But this visitor doesn't need a password. They have a key that fits. |It's a well known technique of attackers. So after a break-in, look into this file, for every user, and for root. Every line must belong to somebody you know.", "One line = one more way in"))
L.scene("app3", "Real application 3: servers without passwords", dict(type="stage", acc="green", items=[
    T("root / 123456 ?", -4.6, 3.2, "0", 0.7, "red", mono=True), T("day and night, on every server", -4.6, 2.2, "0", 0.45, "soft"), row("PasswordAuthentication no", 2.8, "0.2", "green", x=4.0, w=7.8, h=0.52, hot=["0.2"]), row("PermitRootLogin no", 1.5, "0.3", "green", x=4.0, w=7.8, h=0.52, hot=["0.3"]), T("/etc/ssh/sshd_config", 4.0, 0.5, "0.3", 0.42, "soft", mono=True), T("nothing left to guess", 0, -0.7, "1.0", 0.75, "green"), T("test in a second window before you close the first!", 0, -1.8, "1.1", 0.48, "amber")]),
  "Application three. Robots try passwords on every server in the internet, day and night. |How do big clouds stop this? They give you a new Linux server without any password. |In the settings of the login program, it says, no passwords. |And no login for root.",
  ("|Now there's nothing left to guess. A robot could try for a thousand years. |But be careful when you do this yourself. First your key must work. Keep this window open, and test the login in a second one. Otherwise, you've locked yourself out, and many have.", "Keys only. But test before you close"))

L.doubts(
  ("Permissions are too open. What does it want?", [row("$ chmod 600 ~/.ssh/id_ed25519", 2.8, "0.1", "green", w=11.4, h=0.56, hot=["0.1"]), T("others could read your key: ssh refuses it", 0, 1.3, "0.2", 0.55, "red")], "red",
    ("S S H says, permissions are too open. What does it want? |Six hundred. Only you may read this file. |Otherwise others could copy your key, and S S H refuses to use it. Good so.", "")),
  ("I lost my private key. And now?", [T("make a new pair", 0, 2.8, "0.1", 0.75, "green"), T("remove the old lock from every server", 0, 1.6, "0.2", 0.62, "red"), T("nobody can restore it, and that is good", 0, 0.4, "0.3", 0.48, "soft")], "amber",
    ("I've lost my private key. And now? |Make a new pair. |And remove the old lock from every server, before the finder comes. |Nobody can restore a key, and that's good.", "")),
  ("My connection hangs. How do I get out?", [T("Enter   ~   .", 0, 2.7, "0.1", 1.1, "violet", mono=True), T("closes a frozen ssh", 0, 1.3, "0.1", 0.55, "soft", d=12)], "violet",
    ("My window is frozen, not even Control C works. |Press enter, then the tilde, then a point. S S H itself hears this, and hangs up.", "")),
  ("One key for everything?", [B("one key per device", -4.4, 2.6, "0.1", (6.6, 1.5, 0.9), "green", sub="laptop, home PC"), B("not one per server", 4.4, 2.6, "0.2", (6.6, 1.5, 0.9), "steel", sub="the lock may hang on many")], "blue",
    ("Do I need a new key for every server? |Better one for every device of yours. If the laptop is stolen, you remove only this one. |The same lock may hang on many servers.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("which file may you send by mail?", 0, 2.8, "0", 0.8, until="1.0"), T("only the one with .pub", 0, 0.8, "0.1", 0.95, "green", until="1.0"),
    T("the fingerprint has changed", 0, 2.8, "1", 0.85, until="2.0"), T("stop. ask: was the server rebuilt?", 0, 0.8, "1.1", 0.75, "amber", until="2.0"),
    T("copy a.txt to web1, into /tmp", 0, 2.8, "2", 0.8), B("$ scp a.txt asha@web1:/tmp/", 0, 0.8, "2.1", (11.6, 1.4, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. Which of the two files may you send to an administrator? |Only the public one, with pub at the end.",
  "Question two. S S H says, the identification has changed. What do you do? |Stop, and ask. Was the server built new? If nobody knows about it, don't log in.",
  "Question three. Copy a file to the server, into T M P. |S C P, the file, the server, colon, and the folder.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="tunnel", color="blue", at="0.1", lines=["first encrypt,", "then log in"]), dict(big="known", color="amber", at="0.2", lines=["is it the same", "server as before?"]), dict(big="private", color="red", at="0.3", lines=["signs, and", "never leaves you"]), dict(big="public", color="green", at="0.4", lines=["the lock, on", "every server"])]),
  "Let us put it together. |First the tunnel, then the login. |The fingerprint tells you if it's the same server as before. |The private key signs, and never leaves your laptop. |And the public one is the lock on the server.",
  "Make yourself a pair today, with a password on it. You'll need it for your whole life with computers.")
L.scene("end", "", dict(type="end", next="curl and wget"),
  "Now you can reach your own server. But how do you get something from a website, without a browser, only with the terminal? And how do you know that the file you got is really the right one? That's the next video. See you there.")
L.save()
