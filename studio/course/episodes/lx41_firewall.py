"""Linux 41 - The firewall: ufw and nftables."""
from lesson import Lesson
L = Lesson(__file__, "lx41", "The firewall: ufw and nftables", dict(
  title="Linux Firewall: ufw and nftables, Who May Knock on Your Door? | Linux for Cyber Security 41",
  playlist="Linux for Cyber Security",
  description="""You know which doors are open on your computer. Now you put a guard in front of them, with a list: who may come in, and who is ignored? One wrong order of two commands, and you lock yourself out of your own server.

In this lesson:
- What a firewall really looks at
- Default: everything closed, then open single doors
- ufw in four commands, in the right order
- deny or reject: silence, or a clear no
- Why the answers still come in: it remembers
- nftables: what is really behind it
- Real applications: a worm that needed one open door, a database that only one machine may reach, and the door that Docker opens behind the guard's back
- Four common doubts, and three practice questions

Commands in this lesson: sudo ufw allow, sudo ufw enable, ufw status numbered, ufw delete, sudo nft list ruleset

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHO MAY", "COME IN?"], items=[dict(k="block", t="deny incoming", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="allow 22", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'firewall', 'ufw', 'nftables', 'iptables', 'ubuntu firewall', 'docker ufw', 'linux for beginners', 'learn linux', 'cyber security course']))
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




door = lambda x, y, c, at="0", d=0: dict(k="block", t="", pos=[x, y, 0], size=[0.7, 2.6, 1.4], color=c, at=at, delay=d)
L.scene("hook", "", dict(type="stage", acc="red", items=[
    *[B(t, -6.4, 3.4 - i * 1.3, "0", (3.6, 1.0, 0.9), c, mono=True, h=0.5, d=i * 8) for i, (t, c) in enumerate([(": 443", "green"), (": 22", "amber"), (": 5432", "red")])], *[go(-4.4, -0.7, 3.4 - i * 1.3, "0.1", c, d=i * 8) for i, c in enumerate(["green", "amber", "red"])], dict(k="block", t="", pos=[0, 2.1, 0], size=[0.8, 4.0, 1.6], color="violet", at="0.1"), T("the guard", 0, -0.4, "0.1", 0.5, "violet"), go(0.7, 3.6, 3.4, "0.2", "green"), go(0.7, 3.6, 2.1, "0.2", "amber"), B("server", 5.8, 2.6, "0", (3.8, 2.4, 0.9), "blue"), T("not on the list", 2.6, 0.8, "0.3", 0.5, "red")]),
  "Three visitors want to come to your server. |But in front of it, there's a guard with a list. |The first one may go in. The second one, too. |And the third one isn't on the list.",
  "This guard is on every Linux, it's inside the kernel. But mostly, nobody has given it a list. Today, you write it. And I'll show you how you don't lock yourself out.")
L.scene("title", "", dict(type="title", text="The firewall", n=41, at="0.1"),
  "Lesson forty one. |The firewall, U F W, and N F tables.")
L.scene("look", "What does the guard look at?", dict(type="stage", acc="blue", items=[
    *[B(t, -6.3 + i * 4.2, 2.8, a, (3.8, 1.5, 0.9), c, sub=u, mono=True, hot=[a], h=0.5) for i, (t, u, a, c) in enumerate([("203.0.113.5", "from whom?", "0.1", "blue"), (": 443", "which door?", "0.2", "green"), ("tcp", "which way?", "0.3", "violet"), ("new?", "or an old talk?", "0.4", "amber")])], T("it looks at the envelope, not at the letter", 0, 0.9, "1.0", 0.65, "amber"), T("an attack through an allowed door goes through", 0, -0.4, "1.1", 0.55, "red")]),
  "For every packet, the guard asks only a few questions. |From whom is it? |To which door? |T C P or U D P? |And is it a new visitor, or does it belong to a talk that's already running?",
  ("|So it reads the envelope, but not the letter inside. |If your website is open for everybody, then an attack on this website goes through, too. A firewall makes your house smaller. It doesn't repair what's inside.", "It checks the envelope, not the letter"))
L.scene("default", "First close all, then open", dict(type="stage", acc="green", items=[
    B("allow all, forbid the bad", -4.4, 3.0, "0.1", (7.2, 1.3, 0.9), "red", h=0.46), T("you must know every danger", -4.4, 1.8, "0.1", 0.45, "red", d=12), B("forbid all, allow the good", 4.4, 3.0, "0.2", (7.2, 1.3, 0.9), "green", h=0.46, hot=["0.2"]), T("you must know only your own needs", 4.4, 1.8, "0.2", 0.45, "green", d=12), T("forgot something? you notice it at once", 0, 0.0, "1.0", 0.6, "amber"), T("default deny", 0, -1.4, "1.1", 0.8, "green")]),
  "There are two ways to write such a list. |Allow everything, and forbid what's bad. Then you'd have to know all dangers of the world, also the ones of tomorrow. |Or forbid everything, and allow only what you need. You know this list. It has two or three lines.",
  ("|And if you forget something in the second way, a program doesn't work, and you notice it at once. In the first way, nobody notices, only the attacker. |This idea is called default deny, and you'll meet it everywhere in security.", "Closed first. Then open what you need"))
L.scene("ufw", "ufw: four lines, in this order", dict(type="stage", acc="amber", items=[
    *[B(t, -3.4, 3.35 - i * 1.2, a, (9.4, 0.98, 0.9), c, mono=True, hot=[a], h=0.48) for i, (t, a, c) in enumerate([("sudo ufw default deny incoming", "0.1", "steel"), ("sudo ufw allow 22/tcp", "0.2", "red"), ("sudo ufw allow 443/tcp", "0.3", "green"), ("sudo ufw enable", "0.4", "amber")])], *[T(t, 5.2, 3.35 - i * 1.2, a, 0.44, c, d=8) for i, (t, a, c) in enumerate([("close all", "0.1", "soft"), ("your own login!", "0.2", "red"), ("the website", "0.3", "green"), ("now it counts", "0.4", "amber")])], T("enable before allow 22 = locked out", 0, -1.7, "1.0", 0.6, "red")]),
  "On Ubuntu, there's a simple tool for it, U F W, the uncomplicated firewall. |First, close everything that comes from outside. |Then, open twenty two, your own login. |Then the website. |And only now, switch it on.",
  ("|The order is everything. If you switch it on, before twenty two is allowed, your next login stays outside, and the server may be six thousand kilometers away. U F W warns you about it. Read this line, and don't just type yes.", "First allow 22, then enable"))
L.scene("status", "Read the list, change the list", dict(type="stage", acc="blue", items=[
    lap([cmd("sudo ufw status numbered", "0", p="$"), line("     To        Action    From", "0", d=8, color="soft"), line("[ 1] 22/tcp    ALLOW IN  Anywhere", "0", d=14, hl="1.0"), line("[ 2] 443/tcp   ALLOW IN  Anywhere", "0", d=20, color="green"), cmd("sudo ufw allow from 10.0.0.5 to any port 5432", "0.1", p="$"), cmd("sudo ufw delete 1", "1.1", p="$")], x=-2.7, s=1.3, fs=38), T("only this one", 6.5, 1.0, "0.1", 0.46, "green"), T("may talk to", 6.5, 0.4, "0.1", 0.46, "green"), T("the database", 6.5, -0.2, "0.1", 0.46, "green")]),
  "Now look at your list, with numbers. |And you can be more exact. Only this one address may reach the database. This is the most useful line of all.",
  ("|Anywhere means, the whole world. Ask for every line, does it have to be the whole world? |And you delete a line by its number. Then look again, because the numbers move up.", "Not only which door. Also: for whom"))
L.scene("state", "Why do the answers come in?", dict(type="stage", acc="violet", items=[
    B("you", -6.4, 2.6, "0", (3.2, 1.4, 0.9), "blue"), dict(k="block", t="", pos=[0, 2.4, 0], size=[0.7, 3.0, 1.4], color="violet", at="0"), B("website", 6.4, 2.6, "0", (3.4, 1.4, 0.9), "green"), go(-4.6, 4.5, 3.0, "0.1", "amber"), T("note: you called them", 0, 0.3, "0.2", 0.55, "violet"), go(4.5, -4.6, 2.2, "0.3", "green"), T("the answer to a known call: come in", 0, -0.8, "0.3", 0.55, "green"), T("established", 0, -1.9, "1.0", 0.65, "amber", mono=True)]),
  "But wait. If everything from outside is forbidden, how can a website still answer you? |You ask, and the packet goes out. |The guard makes a note. My owner has called this server. |And when the answer comes, the guard looks at the notes, and lets it in.",
  ("|This is called stateful. The word established in the rules means exactly that. So you never have to open a door only to visit websites. Doors are only for people who call you first.", "Answers may come in. Strangers may not"))
L.scene("nft", "What is really behind it: nftables", dict(type="stage", acc="red", items=[
    T("ufw", -6.4, 3.2, "0.1", 0.9, "amber", mono=True), go(-5.2, -3.6, 3.2, "0.1"), T("rules", -2.2, 3.2, "0.1", 0.7, "blue"), go(-0.9, 0.7, 3.2, "0.1", d=12), T("the kernel decides", 4.0, 3.2, "0.1", 0.7, "red"), *[row(t, 2.0 - i * 0.95, a, c, w=11.6, h=0.46) for i, (t, a, c) in enumerate([("chain input { policy drop;", "0.2", "red"), ("  ct state established,related accept", "0.3", "violet"), ("  iif lo accept", "0.4", "steel"), ("  tcp dport { 22, 443 } accept }", "0.5", "green")])], T("$ sudo nft list ruleset", 0, -2.2, "1.0", 0.55, "amber", mono=True)]),
  "|U F W is only a friendly face. It writes rules, and the kernel follows them. The modern language for these rules is N F tables. And now, you can read it! |Drop everything that comes in. |Answers to my own calls are fine. |Talks inside the house, too. |And these two doors are open.",
  ("|With this command, you see what the kernel really has, no matter which tool wrote it. The older tool is I P tables, you'll still find it in many books. Use one tool on a machine, not three.", "ufw is the face, the kernel is the guard"))

L.scene("app1", "Real application 1: a worm that needed one open door", dict(type="stage", acc="red", items=[
    T("12 May 2017", -5.4, 3.3, "0", 0.65, "soft"), B("WannaCry", -4.8, 1.7, "0.1", (4.8, 1.3, 0.9), "red", h=0.7), go(-2.2, 1.0, 1.7, "0.1", "red"), B(": 445", 4.2, 1.7, "0.1", (5.4, 1.3, 0.9), "amber", mono=True, sub="shared folders, Windows", h=0.8), T("more than 150 countries", 0, 0.0, "0.2", 0.7, "red"), T("closed at the edge: this way in is gone", 0, -1.4, "1.0", 0.55, "green")]),
  "Application one. May, twenty seventeen. |A worm, WannaCry, looks for computers with one open door, four hundred and forty five. Behind it are the shared folders of Windows. It jumps from machine to machine, without a single click. |In more than one hundred and fifty countries, computers were encrypted.",
  ("|One of the first pieces of advice was, block this door at the edge of your network. Nobody on the street needs your shared folders. There was also a repair, two months old. You need both. The guard at the door, and the repair in the house.", "Nobody on the street needs this door"))
L.scene("app2", "Real application 2: three rooms in a row", dict(type="stage", acc="green", items=[
    B("the world", -6.6, 2.8, "0", (3.4, 1.3, 0.9), "steel"), go(-4.7, -3.4, 2.8, "0.1", "green"), B("web", -1.8, 2.8, "0.1", (2.8, 1.3, 0.9), "green", mono=True, sub="443 from everybody", h=0.6), go(-0.2, 1.1, 2.8, "0.2", "amber"), B("app", 2.6, 2.8, "0.2", (2.8, 1.3, 0.9), "amber", mono=True, sub="only from web", h=0.6), go(4.2, 5.2, 2.8, "0.3", "red"), B("db", 6.8, 2.8, "0.3", (2.8, 1.3, 0.9), "red", mono=True, sub="only from app", h=0.6, hot=["0.3"]), T("web server broken into? the database is still two doors away", 0, 0.6, "1.0", 0.52, "amber"), T("sudo ufw allow from 10.0.0.5 to any port 5432 proto tcp", 0, -0.8, "1.1", 0.5, "green", mono=True)]),
  "Application two. How does a shop protect its customers? It builds rooms in a row. |The web server talks to the world. |The program behind it talks only to the web server. |And the database talks only to the program. From the street, nobody sees it at all.",
  ("|If somebody breaks into the web server, they're still in the first room. That gives you time, and the next door makes noise. |And you already know the line for it. It's the one with from.", "Rooms in a row, each with its own guard"))
L.scene("app3", "Real application 3: a door behind the guard's back", dict(type="stage", acc="violet", items=[
    row("ufw: deny 8080", 3.2, "0", "green", x=-4.6, w=6.4, h=0.55), row("docker run -p 8080:80 shop", 3.2, "0.1", "red", x=3.8, w=8.4, h=0.5), T("from outside: open!", 0, 1.7, "0.2", 0.9, "red"), T("Docker's rules act before ufw's", 0, 0.5, "0.3", 0.55, "amber"), row("docker run -p 127.0.0.1:8080:80 shop", -1.0, "1.0", "green", w=11.4, h=0.52, hot=["1.0"])]),
  "Application three surprises even professionals. The firewall says, eighty eighty is closed. |Then somebody starts a container, with this door. |And from outside, it's open! |Docker writes its own rules, and they act before U F W even sees the packet. It's written in Docker's own handbook.",
  ("|The simple solution is to put one two seven in front. Then the door is only inside the house. And the lesson is a bigger one. Don't believe your list. Test it from outside, from another machine, with your own knock.", "Don't believe the list. Test from outside"))

L.doubts(
  ("deny or reject?", [B("deny", -4.6, 2.6, "0.1", (6.0, 1.5, 0.9), "red", mono=True, sub="silence: the visitor waits"), B("reject", 4.6, 2.6, "0.2", (6.0, 1.5, 0.9), "amber", mono=True, sub="a clear no, at once"), T("outside: deny.   inside your network: reject", 0, 0.7, "0.3", 0.5, "green")], "red",
    ("Deny or reject, what's the difference? |Deny says nothing, and the visitor waits. |Reject says no, at once. |Many people take deny for the world, and reject inside, because there, somebody looks for a mistake.", "")),
  ("I have a router. Do I need one, too?", [T("the router protects from the street", 0, 2.8, "0.1", 0.6, "blue"), T("not from the guest in your WLAN", 0, 1.6, "0.2", 0.62, "red"), T("and a laptop travels: cafe, hotel", 0, 0.4, "0.3", 0.5, "soft")], "blue",
    ("My router has a firewall already. Do I need one, too? |The router protects you from the street. |But not from a sick device in your own network. |And your laptop goes to cafes and hotels.", "")),
  ("I locked myself out. Is it all over?", [T("the console in your provider's website", 0, 2.8, "0.1", 0.6, "green"), T("it's like a screen and a keyboard there", 0, 1.6, "0.1", 0.48, "soft", d=12), T("sudo ufw allow 22/tcp", 0, 0.3, "0.2", 0.62, "amber", mono=True)], "green",
    ("I've locked myself out. Is it all over? |No. Most providers have a console on their website. It works like a screen and a keyboard on the machine. |There, you open twenty two again.", "")),
  ("Should outgoing be closed, too?", [T("normal: out is allowed", 0, 2.8, "0.1", 0.65, "soft"), T("a server that may only call 3 addresses", 0, 1.6, "0.2", 0.6, "green"), T("a back door cannot phone home", 0, 0.4, "0.2", 0.55, "amber", d=14)], "violet",
    ("Should I close the way out, too? |Normally it's open. |But an important server often needs only two or three addresses outside. If the rest is closed, a back door can't call its owner. It's more work, but very strong.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("a new server, you're in by ssh. first line?", 0, 2.8, "0", 0.7, until="1.0"), B("$ sudo ufw allow 22/tcp", 0, 0.8, "0.1", (9.6, 1.4, 0.9), "green", mono=True, hot=["0.1"], until="1.0"),
    T("only 10.0.0.5 may reach port 5432", 0, 2.8, "1", 0.75, until="2.0"), B("$ sudo ufw allow from 10.0.0.5 to any port 5432", 0, 0.8, "1.1", (15.4, 1.4, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    T("443 is open. is the website safe now?", 0, 2.8, "2", 0.75), T("no: the guard reads only the envelope", 0, 0.8, "2.1", 0.75, "red")]),
  "Your turn. Question one. A new server, and you're connected with S S H. Which door do you allow first? |Twenty two, your own. Then switch it on.",
  "Question two. Only one machine may reach the database. |Allow from this address, to this port.",
  "Question three. Everything is closed, except the website. Is the website safe now? |No. The guard only reads the envelope. The program behind it must be good, too.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="deny", color="red", at="0.1", lines=["first close", "everything"]), dict(big="allow 22", color="amber", at="0.2", lines=["then your login,", "then enable"]), dict(big="from", color="green", at="0.3", lines=["not everybody,", "only who needs it"]), dict(big="test", color="violet", at="0.4", lines=["from outside,", "not from the list"])]),
  "Let us put it together. |First, close everything. |Then allow your own login, and then switch it on. |Say from whom, not only which door. |And test it from outside.",
  "If you have a small server or a virtual machine, do it now, with these four lines. And keep a second window open.")
L.scene("end", "", dict(type="end", next="Your first bash script"),
  "You've typed many commands by now, often the same ones, one after the other. What if you write them into a file, and the computer types them for you, every morning, without a mistake? That's your first program. It's the next video. See you there.")
L.save()
