"""Linux 38 - Ports and ss: the doors of a computer."""
from lesson import Lesson
L = Lesson(__file__, "lx38", "Ports and ss", dict(
  title="Ports and ss: Which Doors Are Open on Your Computer? | Linux for Cyber Security 38",
  playlist="Linux for Cyber Security",
  description="""A computer has one address, but a web server, a login and a database run on it at the same time. How does a packet know where to go? It carries a second number: the port. And right now, some of these doors are open on your own machine. Do you know which ones?

In this lesson:
- A port is a door number, from 0 to 65,535
- The famous doors: 22, 53, 80, 443
- How one web server talks to a thousand people at once
- ss -tulpn, letter by letter
- 127.0.0.1 or 0.0.0.0: the difference that has cost thousands of databases
- Open, closed, silent: three answers
- Real applications: the empty databases of 2017, "address already in use", and a connection that nobody can explain
- Four common doubts, and three practice questions

Commands in this lesson: ss -tulpn, ss -tnp, nc -zv, sudo lsof -i :80

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHICH DOORS", "ARE OPEN?"], items=[dict(k="block", t="0.0.0.0:27017", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="127.0.0.1:5432", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'ports explained', 'ss command', 'open ports linux', 'localhost vs 0.0.0.0', 'mongodb ransom', 'network security', 'linux for beginners', 'learn linux', 'cyber security course']))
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




L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("192.168.1.20", 0, 3.4, "0", (7.0, 1.1, 0.9), "blue", mono=True), *[dict(k="block", t="", pos=[-6.6 + i * 1.65, 1.0, 0], size=[1.1, 2.2, 0.4], color=c, at="0.1", d=i * 5) for i, c in enumerate(["steel", "steel", "green", "steel", "steel", "amber", "steel", "red", "steel"])], *[T(t, x, -0.5, "0.2", 0.5, c, mono=True) for t, x, c in [("22", -3.3, "green"), ("443", 1.65, "amber"), ("27017", 4.95, "red")]], T("one house, 65,536 doors", 0, -1.7, "0.1", 0.6, "soft")]),
  "Your computer is a house with one address. But it has very many doors. |More than sixty five thousand! |Most of them are closed. But behind some, a program is waiting right now for a visitor.",
  "Do you know which ones? An attacker would look at them first. So let us be faster, and look ourselves.")
L.scene("title", "", dict(type="title", text="Ports and ss", n=38, at="0.1"),
  "Lesson thirty eight. |Ports, and S S.")
L.scene("door", "A port is a door number", dict(type="stage", acc="blue", items=[
    B("packet", -6.4, 2.6, "0", (3.4, 1.4, 0.9), "amber", sub="to: 192.168.1.20 : 443"), go(-4.4, -2.8, 2.6, "0.1", "amber"), B("kernel", -0.8, 2.6, "0.1", (3.6, 1.4, 0.9), "blue", sub="whose door is 443?"), *[W([[1.2, 2.6, 0], [2.2, (2.6 + y) / 2, 0.1], [3.2, y, 0]], "0.2" if t == "443" else "0", "green" if t == "443" else "steel") for t, y in [("22", 3.7), ("443", 2.4), ("5432", 1.1)]], *[B(f"{t}  {n}", 5.8, y, "0", (4.8, 1.0, 0.9), c, mono=True, h=0.42, hot=["0.2"] if t == "443" else []) for t, n, y, c in [("22", "sshd", 3.7, "steel"), ("443", "nginx", 2.4, "green"), ("5432", "postgres", 1.1, "steel")]], T("a program must first ask for a door: listen", 0, -0.6, "1.0", 0.55, "amber"), T("nobody behind it? then it is closed", 0, -1.7, "1.1", 0.5, "soft")]),
  "On every packet, there are two numbers. The address leads to the house, and the port leads to the right door. |The kernel looks, whose door is four hundred and forty three? |The web server's. So it gets the packet.",
  ("|A program first has to ask the kernel for a door. This is called, listen. |If nobody listens, the door is closed. So a port isn't something that's open by itself. Behind every open door, there's a program. And a program can have mistakes.", "Open port = a program is listening"))
L.scene("famous", "The famous doors", dict(type="stage", acc="green", items=[
    *[B(t, -6.45 + i * 4.3, 2.6, a, (3.8, 1.8, 0.9), c, mono=True, sub=u, hot=[a], h=0.9) for i, (t, u, a, c) in enumerate([("22", "ssh: remote login", "0.1", "green"), ("53", "DNS: names", "0.2", "violet"), ("80", "http: web, open", "0.3", "red"), ("443", "https: web, encrypted", "0.4", "blue")])], T("below 1024: only root may open them", 0, 0.7, "1.0", 0.55, "amber"), T("the numbers are only an agreement", 0, -0.6, "1.1", 0.55, "soft"), T("a login can also sit behind 443", 0, -1.6, "1.1", 0.5, "red", d=14)]),
  "Some doors are the same everywhere. |Twenty two is the remote login. |Fifty three translates names. |Eighty is the web, |and four hundred and forty three is the web with encryption. That's why you never type a port in the browser. It knows it.",
  ("|The doors below one thousand and twenty four are normally only for root. |But all this is only an agreement. Behind any door, there can be any program. So don't trust the number. Look which program is really there.", "A number is a custom, not a proof"))
L.scene("many", "One door, a thousand visitors", dict(type="stage", acc="violet", items=[
    *[B(t, -5.6, 3.3 - i * 1.3, "0.1", (6.2, 1.0, 0.9), c, mono=True, h=0.42, d=i * 8) for i, (t, c) in enumerate([("203.0.113.5 : 50112", "blue"), ("203.0.113.5 : 50113", "blue"), ("198.51.100.7 : 41020", "violet")])], *[W([[-2.4, 3.3 - i * 1.3, 0], [0.0, (3.3 - i * 1.3 + 2.0) / 2, 0.1], [2.6, 2.0, 0]], "0.2", c) for i, c in enumerate(["blue", "blue", "violet"])], B(": 443", 5.2, 2.0, "0", (4.8, 1.6, 0.9), "green", mono=True, sub="one web server"), T("your side has a door, too: a random one", 0, -0.7, "1.0", 0.55, "amber"), T("4 numbers = one conversation", 0, -1.8, "1.1", 0.55, "green")]),
  "How can a thousand people use the same door at once? |Your browser has a door on its own side, too. A random one, with a high number. |So for every conversation, there are four numbers. Your address, your door, the other address, the other door.",
  ("|If you open two tabs, you use two of your own doors. |And with these four numbers, the server never mixes up two people. When you see a high number like fifty thousand, it's mostly only somebody's own side.", "Two addresses + two ports = one connection"))
L.scene("ss", "See your doors: ss -tulpn", dict(type="stage", acc="amber", items=[
    lap([cmd("sudo ss -tulpn", "0", p="$"), line("State  Local Address:Port  Process", "0.2", color="soft"), line("LISTEN 0.0.0.0:22          sshd", "0.2", color="green", hl="0.2"), line("LISTEN 127.0.0.1:5432      postgres", "0.3", color="blue", hl="0.3"), line("LISTEN 0.0.0.0:27017       mongod", "1.0", color="red", hl="1.0")], x=-2.8, s=1.28, fs=44), T("t tcp   u udp", 6.3, 3.0, "0.1", 0.42, "amber"), T("l listening", 6.3, 2.2, "0.1", 0.42, "amber", d=8), T("p program", 6.3, 1.4, "0.1", 0.42, "amber", d=16), T("n numbers", 6.3, 0.6, "0.1", 0.42, "amber", d=24), T("a database?!", 6.3, -0.7, "1.0", 0.5, "red")]),
  "This is the command. |T and U are the two ways to send, T C P, and U D P. L, only the doors where somebody listens. P, which program. And N, show numbers. |Here's the login. |Here's a database, on door five four three two.",
  "|And here's another database, twenty seven thousand and seventeen. But look at the address in front of it. It's not the same as in the line above. And this small difference is the most important thing in this lesson.")
L.scene("bind", "127.0.0.1 or 0.0.0.0", dict(type="stage", acc="red", items=[
    B("127.0.0.1:5432", -4.6, 3.0, "0.1", (6.6, 1.4, 0.9), "green", mono=True, sub="a door inside the house", hot=["0.1"], h=0.55), T("only programs of this machine", -4.6, 1.7, "0.1", 0.45, "soft", d=12), B("0.0.0.0:27017", 4.6, 3.0, "0.2", (6.6, 1.4, 0.9), "red", mono=True, sub="a door to the street", hot=["0.2"], h=0.55), T("everybody who can reach you", 4.6, 1.7, "0.2", 0.45, "red", d=12), T("does a visitor need this door?", 0, 0.0, "1.0", 0.7, "amber"), T("web: yes.    database: no", 0, -1.3, "1.1", 0.6, "green")]),
  "|One two seven, zero, zero, one. You know it, that's yourself. This door is inside the house. Only programs on the same machine can reach it. |Zero, zero, zero, zero means, on every side of the house. This door goes to the street.",
  ("So ask for every line, |does a visitor from outside need this door? |The web server, yes. The database, no. Only the web server talks to it, and it lives in the same house.", "127.0.0.1 = inside.   0.0.0.0 = everybody"))

L.scene("app1", "Real application 1: the empty databases", dict(type="stage", acc="red", items=[
    T("January 2017", -5.6, 3.3, "0", 0.7, "soft"), row("0.0.0.0:27017   no password", 3.3, "0.1", "red", x=2.8, w=9.6, h=0.55), B("robots try all addresses", -4.2, 1.4, "0.2", (6.8, 1.2, 0.9), "amber", h=0.48), go(-0.6, 1.0, 1.4, "0.2", "red"), B("all data gone. pay!", 4.6, 1.4, "0.3", (6.4, 1.2, 0.9), "red", h=0.5, hot=["0.3"]), T("more than 20,000 databases", 0, -0.2, "0.3", 0.7, "red", d=14), T("the program was fine. the door was wrong", 0, -1.6, "1.0", 0.55, "green")]),
  "Application one. January, twenty seventeen. Many people had installed the database Mongo D B on a server. |The door was open to the whole world, and there was no password. |Robots tried all addresses in the internet, one after the other. |In more than twenty thousand databases, all data was gone, and there was only a letter. Pay, if you want it back.",
  ("|No clever trick was needed. The program did what it was told. Today, it listens only inside the house, if you don't change it. But even now, researchers find thousands that are open. So look at your list after every installation.", "Look at your doors after every install"))
L.scene("app2", "Real application 2: Address already in use", dict(type="stage", acc="amber", items=[
    row("bind: Address already in use", 3.2, "0", "red", w=11, h=0.6), T("one door, one program", 0, 2.0, "0.1", 0.6, "amber"), row("$ sudo ss -tlnp | grep :80", 0.7, "0.2", "green", w=11, h=0.55, hot=["0.2"]), row('LISTEN 0.0.0.0:80  users:(("apache2",pid=771))', -0.5, "0.3", "blue", w=13.6, h=0.44), T("the old web server still sits there", 0, -1.7, "1.0", 0.55, "soft")]),
  "Application two is one that every programmer meets. You start your web server, and it says, address already in use. |One door can only belong to one program. |So who's sitting there? Ask S S, and take only the lines with your door. |Here it is, with its name and its number.",
  ("|An old web server, forgotten by somebody. Now you can decide. Stop it, with system C T L, if it's a service, or take another door for yours. No guessing, no restart of the whole machine.", "Who has my port? ss -tlnp"))
L.scene("app3", "Real application 3: a conversation that nobody can explain", dict(type="stage", acc="violet", items=[
    row("$ sudo ss -tnp state established", 3.3, "0.1", "green", w=12, h=0.52), row("192.168.1.20:22      192.168.1.5:51002    sshd", 2.0, "0.2", "steel", w=14.6, h=0.44), row("192.168.1.20:48822   203.0.113.66:4444   bash", 0.8, "0.3", "red", w=14.6, h=0.44, hot=["0.3"]), T("bash talks to a stranger?", 0, -0.4, "0.3", 0.65, "red", d=12), T("a door from inside to outside", 0, -1.6, "1.0", 0.55, "amber")]),
  "Application three. Doors are one half. The other half is, who's talking right now? |This line shows it. |Here's your own login, from your laptop. Good. |And here, a bash is talking to an unknown address outside. A shell on your machine, and at the other end, a stranger!",
  ("|Attackers like this way, because many firewalls only look at visitors who want to come in. But here, your own machine called them. Do you remember the family tree of processes? Look who started this bash, save the evidence, and then call for help.", "Not only who listens. Who talks?"))

L.doubts(
  ("How do I test a door from outside?", [row("$ nc -zv 192.168.1.20 443", 2.8, "0.1", "green", w=10.6, h=0.6, hot=["0.1"]), T("open:  succeeded!", -4.4, 1.3, "0.2", 0.5, "green"), T("closed:  refused", 0.6, 1.3, "0.2", 0.5, "red", d=10), T("firewall:  silence", 5.4, 1.3, "0.2", 0.5, "amber", d=20), T("only your own machines, or with permission", 0, -0.3, "0.3", 0.5, "soft")], "green",
    ("How do I test a door from outside? |With N C, that's net cat. |There are three answers. Open, refused, or silence, then a firewall is in front of it. |Do it only on your own machines, or with permission.", "")),
  ("TCP or UDP: what is the difference?", [B("TCP", -4.6, 2.6, "0.1", (6.0, 1.5, 0.9), "blue", sub="like a phone call: did you get it?"), B("UDP", 4.6, 2.6, "0.2", (6.0, 1.5, 0.9), "amber", sub="like calling out: fast, no answer")], "blue",
    ("T C P or U D P, what's the difference? |T C P is like a phone call. Everything is confirmed. |U D P just calls out. It's fast, but nobody checks. Good for games, for calls, and for names.", "")),
  ("Should I hide my SSH on another port?", [T("22 -> 2222", 0, 2.8, "0.1", 0.95, "amber", mono=True), T("fewer robots in your log", 0, 1.5, "0.1", 0.5, "green", d=12), T("not safer: a key is safer", 0, 0.3, "0.2", 0.6, "red")], "amber",
    ("Should I move my login to another door? |Then there are fewer robots in your log, that's nice. |But it isn't a lock. Somebody who searches will find it. Use a key, that's the next lesson.", "")),
  ("Many lines with [::]. What is that?", [T("[::]:22", 0, 2.8, "0.1", 1.0, "violet", mono=True), T("the same, for IPv6: everybody", 0, 1.4, "0.1", 0.6, "amber", d=12), T("[::1] = only inside", 0, 0.2, "0.2", 0.6, "green")], "violet",
    ("What are these double points in brackets? |That's the same as the four zeros, but for I P version six. The door is open to everybody. |With a one, it's only inside.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    row("LISTEN 0.0.0.0:6379 redis", 2.8, "0", "red", w=10.6, h=0.6, until="1.0"), T("good or bad?", 0, 1.5, "0", 0.55, "soft", until="1.0", d=10), T("bad: a database, open to everybody", 0, 0.0, "0.1", 0.75, "red", until="1.0"),
    T("nc says: refused", 0, 2.8, "1", 0.85, until="2.0"), T("the machine is there, but nobody listens", 0, 0.8, "1.1", 0.75, "green", until="2.0"),
    T("which program has port 8080?", 0, 2.8, "2", 0.8), B("$ sudo ss -tlnp | grep :8080", 0, 0.8, "2.1", (12.0, 1.4, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. You see this line on a server. Good or bad? |Bad. Redis is a database, and this door is open to everybody.",
  "Question two. You test a door, and the answer is, refused. What does that tell you? |The machine is there, but nobody listens at this door.",
  "Question three. Which program has the door eighty eighty? |S S, and grep.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="port", color="blue", at="0.1", lines=["a door, and a", "program behind it"]), dict(big="ss -tulpn", color="amber", at="0.2", lines=["show me", "all doors"]), dict(big="127.0.0.1", color="green", at="0.3", lines=["inside", "the house"]), dict(big="0.0.0.0", color="red", at="0.4", lines=["open to", "the street"])]),
  "Let us put it together. |A port is a door, and behind every open one, there's a program. |S S shows you all doors. |One two seven is inside the house. |And four zeros are open to the street.",
  "Now run it on your own machine, and explain every line. A door that you can't explain is a question that you must answer.")
L.scene("end", "", dict(type="end", next="SSH and keys"),
  "One of these doors is the most important of all, door twenty two. Through it, you can work on a computer on the other side of the world, as if you were sitting in front of it. But how do you prove who you are, without ever sending a password? That's the next video. See you there.")
L.save()
