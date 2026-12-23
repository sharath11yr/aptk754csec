"""Linux 37 - ip, ping and what they send."""
from lesson import Lesson
L = Lesson(__file__, "lx37", "ip and ping", dict(
  title="ip and ping: Your Address, and What Really Goes Over the Wire | Linux for Cyber Security 37",
  playlist="Linux for Cyber Security",
  description="""You ask another computer: are you there? Some milliseconds later, the answer is back, from the other side of the world. What was sent? Which way did it take? And why does your computer have an address that thousands of other computers have, too? In this lesson you follow one small packet all the way.

In this lesson:
- Your address, and how to read it
- Neighbours or far away: what /24 means
- The gateway: the door of your network
- What is in a ping packet
- TTL: the number that stops lost packets
- Why the light is too slow for your game
- Real applications: finding the broken place in four steps, the day when Facebook disappeared, and servers that don't answer on purpose
- Four common doubts, and three practice questions

Commands in this lesson: ip addr, ip route, ip neigh, ping -c 4, traceroute, tracepath

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["ARE YOU", "THERE?"], items=[dict(k="block", t="ping", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="blue", at="0", mono=True), dict(k="block", t="64 bytes back", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'ip addr', 'ping command', 'private ip address', 'default gateway', 'ttl', 'traceroute', 'linux networking', 'learn linux', 'cyber security course']))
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




L.scene("hook", "", dict(type="stage", acc="blue", items=[
    B("you", -6.4, 2.8, "0", (3.4, 1.5, 0.9), "blue"), go(-4.5, 4.5, 3.1, "0.1", "amber"), T("are you there?", 0, 3.9, "0.1", 0.55, "amber"), B("server", 6.4, 2.8, "0", (3.4, 1.5, 0.9), "green"), go(4.5, -4.5, 2.4, "0.2", "green"), T("yes!", 0, 1.7, "0.2", 0.55, "green"), T("6,000 km away.   80 milliseconds", 0, 0.1, "0.3", 0.75), T("which way did it take?", 0, -1.4, "1.0", 0.6, "soft")]),
  "You ask a computer on another continent, |are you there? |And it says, yes. |Six thousand kilometers there, and six thousand back, in less than a tenth of a second. That's faster than you can blink.",
  "|What did you send? Which way did it take? And how did the answer find you, in the middle of billions of computers? Let us go with this small packet.")
L.scene("title", "", dict(type="title", text="ip and ping", n=37, at="0.1"),
  "Lesson thirty seven. |I P, ping, and what they send.")
L.scene("addr", "Your address", dict(type="stage", acc="green", items=[
    lap([cmd("ip addr", "0", p="$"), line("1: lo", "0.1", color="soft"), line("   inet 127.0.0.1/8", "0.1", color="soft", hl="0.1"), line("2: eth0", "0.2", color="blue"), line("   link/ether 52:54:00:a1:b2:c3", "1.0", color="violet", hl="1.0"), line("   inet 192.168.1.20/24", "0.2", color="green", hl="0.2")], x=-2.9, s=1.25, fs=48), T("I talk to myself", 6.2, 2.7, "0.1", 0.45, "soft"), T("my address", 6.2, 0.9, "0.2", 0.55, "green"), T("the number of the card", 6.2, 1.8, "1.0", 0.4, "violet")]),
  "I P, A D D R, shows your addresses. |The first one is always there. One two seven, zero, zero, one. That's yourself. A program can talk to another one on the same machine with it. |And the second one is your real address in your network. Four numbers, each from zero to two hundred and fifty five.",
  ("|There's also a longer number, the one of your network card. It's for the last few meters, from the router to you. The address with the four numbers is for the way through the whole world.", "127.0.0.1 = always yourself"))
L.scene("net", "Neighbour, or far away?", dict(type="stage", acc="amber", items=[
    B("192.168.1", -3.6, 3.0, "0.1", (6.0, 1.3, 0.9), "green", mono=True, sub="the street", hot=["0.1"], h=0.65), B(".20", 1.6, 3.0, "0.2", (3.0, 1.3, 0.9), "amber", mono=True, sub="the house", h=0.65), B("/24", 5.4, 3.0, "0", (3.0, 1.3, 0.9), "blue", mono=True, h=0.65), T("192.168.1.35:  same street. go directly", -0.2, 1.2, "0.3", 0.52, "green"), T("93.184.215.14:  another street. to the gateway!", -0.2, 0.2, "0.4", 0.52, "red"), row("$ ip route      default via 192.168.1.1", -1.4, "1.0", "blue", w=13, h=0.52, hot=["1.0"])]),
  "Behind the address, there's a slash and twenty four. It means, |the first three numbers are the street, |and the last one is the house. |If somebody has the same street, your computer sends the packet directly. |If not, it gives it to the gateway.",
  ("|I P route shows who that is. Default via, that means, everything that I don't know goes there. In your home, it's the router. It's the door of your street to the world. If this door is broken, you can still talk to your neighbours, but to nobody else.", "Same street: direct.   Else: the gateway"))
L.scene("private", "Why thousands have your address", dict(type="stage", acc="violet", items=[
    *[B(t, -5.6, 3.1 - i * 1.4, "0.1", (5.4, 1.1, 0.9), "blue", mono=True, h=0.5, d=i * 8) for i, t in enumerate(["10. ...", "172.16 - 172.31", "192.168. ..."])], T("private: free for every home", -5.6, -1.3, "0.1", 0.42, "soft", d=24), go(-2.6, -0.8, 1.7, "0.2", "amber"), B("router", 1.2, 1.7, "0.2", (3.6, 1.6, 0.9), "amber", sub="writes its own address on it", hot=["0.2"], h=0.5), go(3.2, 4.5, 1.7, "0.3", "green"), B("internet", 6.4, 1.7, "0.3", (3.4, 1.6, 0.9), "green", h=0.5), T("one address outside, for the whole family", 1.8, -0.2, "1.0", 0.48, "green")]),
  "Your friend probably has an address like yours, too. How can that work? |Some groups of addresses are private. Everybody may use them at home, but in the internet, nobody knows them. |So your router writes its own address on every packet, and remembers whose it was. |Only this address is seen in the world.",
  ("|So from outside, your whole family looks like one computer. When you see an address in a log, ask first, is it private, or from the world? It's the difference between, somebody in our house, and somebody from outside.", "10.   172.16-31.   192.168.  = private"))
L.scene("packet", "What is in a ping?", dict(type="stage", acc="green", items=[
    *[B(t, -5.7 + i * 5.7, 3.0, a, (5.2, 1.6, 0.9), c, sub=u, hot=[a], h=0.5) for i, (t, u, a, c) in enumerate([("from, to", "two addresses", "0.1", "blue"), ("echo request, 1", "please send it back", "0.2", "amber"), ("56 bytes", "any content", "0.3", "steel")])], row("64 bytes from 93.184.215.14: icmp_seq=1 ttl=52 time=81 ms", 0.9, "1.0", "green", w=15.8, h=0.4), T("which one", -1.0, -0.2, "1.0", 0.45, "amber"), T("ttl", 3.0, -0.2, "1.1", 0.45, "violet"), T("there and back", 6.0, -0.2, "1.2", 0.45, "green"), T("like the sound of a submarine: ping", 0, -1.7, "1.3", 0.5, "soft")]),
  "What do you send with ping? A small packet. |In front, two addresses, from, and to. |Then, I'm an echo request, number one. |And some bytes without any meaning. The other side sends the same ones back.",
  ("And this is the answer. |Which packet it was. If a number is missing, it got lost on the way. |T T L, we'll see it in a second. |And the time, there and back. |The name comes from submarines. They send a sound, ping, and listen to the echo.", "ping = send it back to me, please"))
L.scene("ttl", "TTL: against lost packets", dict(type="stage", acc="red", items=[
    *[B(t, -6.8 + i * 3.4, 2.7, a, (2.8, 1.3, 0.9), c, mono=True, sub=u, h=0.6) for i, (t, u, a, c) in enumerate([("64", "you", "0", "blue"), ("63", "router 1", "0.1", "steel"), ("62", "router 2", "0.1", "steel"), ("61", "router 3", "0.1", "steel"), ("...", "goal", "0.1", "green")])], *[go(-5.3 + i * 3.4, -4.9 + i * 3.4, 2.7, "0.1", "amber", d=i * 8) for i in range(4)], T("0: thrown away. a message goes back", 0, 1.0, "0.2", 0.55, "red"), B("traceroute", 0, -0.6, "1.0", (6.0, 1.2, 0.9), "green", mono=True, sub="TTL 1, 2, 3 ... who answers?", hot=["1.0"])]),
  "On every packet, there's a number, often sixty four at the start. |Every router on the way takes one away. |If it's zero, the packet is thrown away, and the sender gets a message. Without it, a lost packet could run in a circle for ever.",
  ("And somebody had a clever idea. |Trace route sends a packet with only one. It dies at the first router, and this router says so. Then with two, with three. And so, one after the other, all stations on the way tell you their names.", "Every router: minus one"))

L.scene("app1", "Real application 1: find the broken place in 4 steps", dict(type="stage", acc="green", items=[
    *[B(t, -4.2, 3.3 - i * 1.2, a, (8.2, 0.98, 0.9), c, mono=True, hot=[a], h=0.46) for i, (t, a, c) in enumerate([("ip addr", "0.1", "blue"), ("ping 192.168.1.1", "0.2", "green"), ("ping 1.1.1.1", "0.3", "amber"), ("ping example.com", "0.4", "violet")])], *[T(t, 4.6, 3.3 - i * 1.2, a, 0.44, c, d=8) for i, (t, a, c) in enumerate([("no address? cable, or router", "0.1", "blue"), ("no? the way to the router", "0.2", "green"), ("no? the line of the provider", "0.3", "amber"), ("only this fails? DNS, the names", "0.4", "violet")])], T("from near to far", 0, -1.7, "1.0", 0.65, "soft")]),
  "Application one is your new superpower. Somebody shouts, the internet is broken! You check it from near to far. |Do I have an address? If not, it's the cable, or the router. |Does the router answer? If not, the problem is in your own home. |Does a computer outside answer, by its number? If not, it's the line of your provider. |And does it also work with a name?",
  ("If only the last one fails, the internet works, but nobody translates names into numbers. |Four lines, one minute, and you know where the broken place is. That's how people work in every big company, too.", "Near, router, world, names"))
L.scene("app2", "Real application 2: the day when Facebook disappeared", dict(type="stage", acc="red", items=[
    T("4 October 2021", -5.0, 3.3, "0", 0.7, "soft"), B("facebook.com = ?", 3.4, 3.3, "0.1", (8.0, 1.2, 0.9), "red", mono=True, h=0.55), B("name servers", -4.4, 1.2, "0.2", (6.0, 1.3, 0.9), "violet", sub="running, but ..."), W([[-1.2, 1.2, 0], [0.2, 1.4, 0.1], [1.4, 1.2, 0]], "0.2", "red"), B("no way to them", 4.6, 1.2, "0.2", (5.8, 1.3, 0.9), "red", sub="the routes were withdrawn", hot=["0.2"]), T("about 6 hours. Instagram and WhatsApp, too", 0, -0.6, "0.3", 0.55, "amber"), T("the servers were fine. nobody could find them", 0, -1.8, "1.0", 0.55, "green")]),
  "Application two. Fourth of October, twenty twenty one. |Suddenly, nobody in the world knows the name Facebook any more. Many people think it's an attack. But it was a mistake during work on their own network. |The routers told the world, there's no way to us any more. So nobody could reach the name servers. |Facebook, Instagram, and WhatsApp were gone for about six hours.",
  ("|The servers were fine. Only the way to them was missing. So when something is down, don't only look at the machine. Look at the way, and at the names.", "Down can also mean: no way to it"))
L.scene("app3", "Real application 3: silence on purpose", dict(type="stage", acc="violet", items=[
    B("you", -6.4, 2.6, "0", (3.2, 1.3, 0.9), "blue"), go(-4.6, -1.6, 2.6, "0.1", "amber"), dict(k="block", t="", pos=[-0.6, 2.6, 0], size=[0.6, 2.6, 1.2], color="red", at="0.1"), T("firewall", -0.6, 0.9, "0.1", 0.45, "red"), B("server", 4.4, 2.6, "0.2", (5.4, 1.3, 0.9), "green", sub="working well", hot=["0.2"]), T("no answer to ping is not \"off\"", 0, -0.3, "1.0", 0.65, "amber"), T("many clouds block it from the start", 0, -1.5, "1.1", 0.5, "soft")]),
  "Application three. You ping a server, and get nothing. Is it off? |Perhaps there's a firewall in front of it that throws away your question. |Behind it, the server works very well, and serves thousands of people.",
  ("|So no answer means only, no answer. |In many clouds, new servers don't answer ping, until you allow it. So the better question is, does the service answer? For this, you need doors, and they come in the next lesson.", "Silence is not proof"))

L.doubts(
  ("What is IPv6?", [T("2606:4700:4700::1111", 0, 2.8, "0.1", 0.7, "blue", mono=True), T("4 billion addresses were not enough", 0, 1.5, "0.2", 0.55, "amber"), T("the same idea, longer numbers", 0, 0.4, "0.2", 0.5, "soft", d=14)], "blue",
    ("There's also a long address with letters. What's that? |That's I P version six. |The old system has about four billion addresses, that's not enough for everybody. The idea is the same.", "")),
  ("ifconfig: command not found", [B("ifconfig", -4.6, 2.6, "0.1", (5.6, 1.5, 0.9), "steel", mono=True, sub="the old tool"), B("ip", 4.6, 2.6, "0.2", (5.6, 1.5, 0.9), "green", mono=True, sub="today: ip a", hot=["0.2"])], "green",
    ("In my old book, it says I F config. It's not there! |This tool is old, and many systems don't have it any more. |Take I P, and A alone is enough.", "")),
  ("Does ping stop by itself?", [T("Windows: after 4", -4.6, 2.6, "0.1", 0.6, "soft"), T("Linux: never", 4.6, 2.6, "0.1", 0.7, "amber"), T("Ctrl C,  or  ping -c 4", 0, 0.8, "0.2", 0.7, "green", mono=True)], "amber",
    ("Ping doesn't stop! |On Linux, it runs until you stop it. |Control C, or count with C, four.", "")),
  ("Can my ping get faster?", [T("light in glass: 200,000 km per second", 0, 2.8, "0.1", 0.6, "blue"), T("6,000 km there and back: at least 60 ms", 0, 1.6, "0.2", 0.6, "amber"), T("so big websites have copies near you", 0, 0.2, "0.3", 0.55, "green")], "violet",
    ("Can I make the time shorter? Only a bit. |Even light needs time in the glass. |Six thousand kilometers there and back, that's at least sixty milliseconds. |That's why big websites put copies near you.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("you: 192.168.1.20/24.   goal: 192.168.1.77", 0, 2.8, "0", 0.6, until="1.0", mono=True), T("the same street: direct", 0, 0.8, "0.1", 0.9, "green", until="1.0"),
    T("ping 1.1.1.1 works.  ping example.com fails", 0, 2.8, "1", 0.55, until="2.0", mono=True), T("the names: DNS", 0, 0.8, "1.1", 1.0, "green", until="2.0"),
    T("in the log: login from 10.0.3.7", 0, 2.8, "2", 0.65, mono=True), T("private: from inside your own network!", 0, 0.8, "2.1", 0.75, "red")]),
  "Your turn. Question one. Does this packet need the gateway? |No. The same street, so it goes directly.",
  "Question two. The number works, the name doesn't. What's broken? |The translation of names, D N S.",
  "Question three. A strange login comes from an address with ten in front. What does that tell you? |It comes from inside your own network. That's more serious than one from outside.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="address", color="green", at="0.1", lines=["street,", "and house"]), dict(big="gateway", color="amber", at="0.2", lines=["the door to", "the world"]), dict(big="ping", color="blue", at="0.3", lines=["send it back,", "how long?"]), dict(big="near -> far", color="violet", at="0.4", lines=["find the", "broken place"])]),
  "Let us put it together. |An address has a street and a house. |What isn't in your street goes to the gateway. |Ping asks for an echo, and measures the time. |And if something is broken, search from near to far.",
  "Now do these four steps on your own machine, while everything works. Then you know how it looks when it's healthy.")
L.scene("end", "", dict(type="end", next="Ports and ss"),
  "Now the packet reaches the right computer. But there, a web server is running, a login, a database. For whom is it? For this, there's a second number, the door. And you should know which doors are open on your own machine. That's the next video. See you there.")
L.save()
