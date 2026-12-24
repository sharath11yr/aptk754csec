"""Linux 40 - curl and wget."""
from lesson import Lesson
L = Lesson(__file__, "lx40", "curl and wget", dict(
  title="curl and wget: The Web Without a Browser | Linux for Cyber Security 40",
  playlist="Linux for Cyber Security",
  description="""You want a file from the internet. But your server has no browser, no mouse, no screen. One command, and the website speaks to you directly, without colours and pictures. You see what a browser hides from you.

In this lesson:
- What a browser really sends: one question in plain words
- curl, and the first lines of the answer
- 200, 301, 404, 500: what the numbers tell you
- -o, -O, -L: save it, and follow it
- wget: for big files and bad lines
- sha256sum: is it the right file?
- Real applications: a video program with a back door in 2017, a robot that watches your website, and the secret address in every cloud
- Four common doubts, and three practice questions

Commands in this lesson: curl, curl -I, curl -L, curl -o, curl -fsS, wget, wget -c, sha256sum

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["THE WEB WITHOUT", "A BROWSER"], items=[dict(k="block", t="curl -I", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="blue", at="0", mono=True), dict(k="block", t="200 OK", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'curl command', 'wget', 'http status codes', 'sha256sum', 'linux mint hack', 'ssrf', 'linux for beginners', 'learn linux', 'cyber security course']))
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
    dict(k="rack", pos=[-6.2, 1.8, 0], at="0", s=0.75), T("no browser. no mouse. no screen", -5.4, -0.6, "0", 0.42, "soft"), B("$ curl https://example.com", 2.6, 3.0, "0.1", (10.4, 1.2, 0.9), "green", mono=True, h=0.52, hot=["0.1"]), *[T(t, 2.6, 1.6 - i * 0.75, "0.2", 0.5, "blue", mono=True, d=i * 8) for i, t in enumerate(["<html>", "<h1>Example Domain</h1>", "<p>This domain is ...</p>"])], T("the web, without make-up", 2.6, -1.4, "0.3", 0.65, "amber")]),
  "Your server needs a file from the internet. But it has no browser, no mouse, not even a screen. |One command, |and the website is there, as text. |No colours, no pictures. You see the web without make-up.",
  "And that's more than a trick for servers. You see things that a browser hides from you. That's why everybody who works in security uses this command every day.")
L.scene("title", "", dict(type="title", text="curl and wget", n=40, at="0.1"),
  "Lesson forty. |Curl, and W get.")
L.scene("ask", "What does a browser really send?", dict(type="stage", acc="green", items=[
    B("you", -6.6, 2.8, "0", (2.8, 1.4, 0.9), "blue"), go(-5.0, 4.6, 3.2, "0.1", "amber"), T("GET /news HTTP/1.1", 0, 3.9, "0.1", 0.55, "amber", mono=True), B("server", 6.6, 2.8, "0", (3.2, 1.4, 0.9), "green"), go(4.6, -5.0, 2.4, "0.2", "green"), T("HTTP/1.1 200 OK", 0, 1.7, "0.2", 0.55, "green", mono=True), T("$ curl -v    shows both", 0, 0.4, "1.0", 0.6, "blue", mono=True), T(">  you say", -3.0, -0.8, "1.0", 0.5, "amber", mono=True, d=10), T("<  the server says", 3.0, -0.8, "1.0", 0.5, "green", mono=True, d=18)]),
  "What does a browser really send? Only some lines of text! |Get me the page, news. |And the server answers, two hundred, okay, and then the page. That's the whole web.",
  ("|With V, curl shows you both sides. Arrow to the right, that's you. Arrow to the left, that's the server. A browser asks like this for every single picture, often a hundred times for one page.", "The web = question and answer, in text"))
L.scene("codes", "The number at the front", dict(type="stage", acc="amber", items=[
    row("$ curl -I https://example.com/old", 3.5, "0", "blue", w=11.6, h=0.55), *[B(t, -6.3 + i * 4.2, 1.5, a, (3.8, 1.8, 0.9), c, mono=True, sub=u, hot=[a], h=0.95) for i, (t, u, a, c) in enumerate([("200", "here you are", "0.1", "green"), ("301", "it lives there now", "0.2", "blue"), ("404", "I don't have that", "0.3", "amber"), ("500", "I made a mistake", "0.4", "red")])], T("4..  you asked wrong.   5..  the server is broken", 0, -0.8, "1.0", 0.58, "soft"), T("403: I know it, but not for you", 0, -1.9, "1.1", 0.52, "red")]),
  "With a big I, you only get the first lines, without the page. In front, there's a number. |Two hundred. Here you are. |Three hundred and one. It lives at another address now. |Four hundred and four. I don't have that. |And five hundred. I've made a mistake.",
  ("|So the first digit tells you whose fault it is. Four, you've asked for something wrong. Five, the server is broken. |And four hundred and three means, I know it, but it's not for you. For somebody who tests security, that's an interesting answer.", "4 = you.   5 = the server"))
L.scene("save", "Save it", dict(type="stage", acc="violet", items=[
    *[B(t, -3.4, 3.3 - i * 1.25, a, (9.6, 1.0, 0.9), c, mono=True, hot=[a], h=0.46) for i, (t, a, c) in enumerate([("curl -O https://site.org/tool.zip", "0.1", "green"), ("curl -o new.zip https://site.org/...", "0.2", "blue"), ("curl -L https://site.org/latest", "0.3", "amber")])], *[T(t, 5.2, 3.3 - i * 1.25, a, 0.44, c, d=8) for i, (t, a, c) in enumerate([("keep its name", "0.1", "green"), ("your own name", "0.2", "blue"), ("follow a 301", "0.3", "amber")])], T("a file of 162 bytes? you saved the sign, not the goal", 0, -0.9, "1.0", 0.52, "red"), T("-f:  404 = an error, not a file", 0, -2.0, "1.1", 0.52, "green")]),
  "Without an option, curl prints everything on the screen. To save it, |take a big O. The file keeps its name. |With a small one, you choose the name. |And L means, follow the sign, if it lives somewhere else now.",
  ("|If your download is only some bytes long, look into it. Mostly it's the sign, moved, and not the file. Then you need the L. |And with F, curl says, that's an error, when the page isn't there. Without it, you save the error page, and think that's your program.", "-L follow.   -f fail.   -O save"))
L.scene("wget", "wget: for big files and bad lines", dict(type="stage", acc="blue", items=[
    row("$ wget https://site.org/linux.iso", 3.3, "0", "green", x=-2.4, w=11.0, h=0.52), dict(k="block", t="", pos=[-2.6, 1.7, 0], size=[7.8, 0.8, 0.7], color="green", at="0.1"), dict(k="block", t="", pos=[3.9, 1.7, 0], size=[5.0, 0.8, 0.7], color="steel", at="0.1"), T("61 %   connection lost", 4.0, 0.7, "0.1", 0.45, "red", d=14), row("$ wget -c https://site.org/linux.iso", -0.4, "0.2", "amber", x=-2.0, w=11.8, h=0.52, hot=["0.2"]), T("continue at 61 %", 5.8, -0.4, "0.2", 0.42, "amber"), T("curl: talk to a server.   wget: fetch files", 0, -1.8, "1.0", 0.56, "soft")]),
  "And W get? It's made for one thing, to fetch files. It saves by itself, and tries again by itself. |Your line breaks at sixty one percent of a big file? |C, continue, and it goes on right there.",
  ("|So which one? If you want to talk to a server, take curl. If you want a big file, take W get. On many small systems, only one of the two is there, so it's good to know both.", "curl talks. wget fetches"))
L.scene("sha", "Is it the right file?", dict(type="stage", acc="red", items=[
    row("$ sha256sum linux.iso", 3.4, "0.1", "blue", w=9.0, h=0.55), row("5891b5b522d5 ... f6be03", 2.1, "0.1", "green", w=9.0, h=0.5, hot=["0.1"]), T("yours", 6.2, 2.1, "0.1", 0.45, "soft"), row("5891b5b522d5 ... f6be03", 0.9, "0.2", "green", w=9.0, h=0.5), T("on their page", 6.6, 0.9, "0.2", 0.42, "soft"), T("one letter changed:", -5.2, -0.6, "1.0", 0.5, "red"), row("622cb3371c1a ... 8c2525", -0.6, "1.0", "red", x=2.6, w=8.6, h=0.5), T("the fingerprint of a file", 0, -1.9, "1.1", 0.5, "soft")]),
  "You've got the file. But is it complete, and is it the right one? |This command calculates a fingerprint, from every byte. |The project shows the same number on its page. If both are the same, your file is exactly theirs.",
  ("|If only one letter in the whole file changes, you get a completely different number. I tried it, hello, and hallo. |You don't have to compare everything by eye. With minus C, and a list, the computer does it for you.", "Same number = same file"))

L.scene("app1", "Real application 1: a program with a back door", dict(type="stage", acc="red", items=[
    T("May 2017", -5.2, 3.3, "0", 0.6, "soft"), B("HandBrake", -4.2, 1.8, "0.1", (6.4, 1.3, 0.9), "green", sub="the real download", h=0.55), go(-0.8, 1.0, 1.8, "0.2", "red"), B("another file", 4.4, 1.8, "0.2", (6.0, 1.3, 0.9), "red", sub="with a back door", hot=["0.2"], h=0.55), T("one of two servers was changed", 0, 0.5, "0.2", 0.48, "red", d=14), T("the numbers do not fit!", 0, -0.7, "0.3", 0.7, "amber"), T("best: a signature, or the number from a second place", 0, -1.9, "1.0", 0.48, "green")]),
  "Application one. May, twenty seventeen. |People download HandBrake, a free program for videos on the Mac. The address is the real one, everything looks normal. |But attackers had been on one of the two download servers. For four days, there was another file, with a back door inside. |Whoever compared the numbers could see it.",
  ("But think one step further. Whoever can change the file on a server can change a number on the same server, too. |So better is a signature, as you know it from A P T, or the number from a second place. Here, the website of the project was on another server, and the attackers didn't get there.", "The number from a second place"))
L.scene("app2", "Real application 2: a robot watches your website", dict(type="stage", acc="green", items=[
    row("*/5 * * * *  /usr/local/bin/check.sh", 3.3, "0.1", "amber", w=12, h=0.5), row("curl -fsS -m 10 -o /dev/null https://shop.example", 2.0, "0.2", "green", w=15, h=0.44, hot=["0.2"]), B("0: fine", -3.4, 0.3, "0.3", (5.2, 1.2, 0.9), "green"), B("22: error 404, 500", 3.4, 0.3, "0.3", (6.0, 1.2, 0.9), "red", h=0.48, d=12), T("no answer in 10 seconds: alarm, too", 0, -1.2, "1.0", 0.55, "amber")]),
  "Application two. How do you find out that your shop is down, before your customers do? |Every five minutes, a small script runs, with cron. |In it, there's only one important line. F, tell me about errors. M ten, wait ten seconds at most. And we don't need the page, so away with it. |Zero means, fine. Twenty two means, there was an error. You know these numbers.",
  ("|And if nothing comes for ten seconds, that's an alarm, too. Big monitoring services do exactly this, only from many countries at the same time.", "curl + cron = your own guard"))
L.scene("app3", "Real application 3: the secret address in the cloud", dict(type="stage", acc="violet", items=[
    row("http://169.254.169.254/", 3.3, "0.1", "amber", w=10, h=0.6, hot=["0.1"]), T("only from inside a cloud server: who am I? my keys?", 0, 2.2, "0.1", 0.48, "soft", d=12), B("attacker", -6.2, 0.6, "0.2", (3.6, 1.2, 0.9), "red"), go(-4.2, -2.2, 0.6, "0.2", "red"), B("your server", 0.2, 0.6, "0.2", (4.4, 1.2, 0.9), "steel", sub="please fetch this page"), go(2.6, 4.2, 0.6, "0.3", "amber"), B("the keys", 6.2, 0.6, "0.3", (3.6, 1.2, 0.9), "amber"), T("Capital One 2019: about 100 million people", 0, -0.9, "0.4", 0.55, "red"), T("never fetch any address a stranger gives you", 0, -2.0, "1.0", 0.52, "green")]),
  "Application three. In many clouds, there's a special address. |Only the server itself can reach it, and there, it gets its own keys for the cloud. That's practical. |But some programs fetch a page for a visitor, for example, to show a preview. And what if the visitor gives them exactly this address? |Then your own server fetches its keys, for a stranger! |In twenty nineteen, a break-in at the bank Capital One went most probably this way.",
  ("|So a program must never fetch every address that a stranger gives it. And the clouds have changed something, too. In the newer version, you first need a ticket, and a simple question isn't enough any more. This trick has a name, S S R F, and it comes back in our web course.", "Your server must not be a messenger"))

L.doubts(
  ("curl | bash: may I do that?", [T("lesson 18: you run what you haven't read", 0, 2.8, "0.1", 0.6, "red"), row("curl -fsSL https://... -o i.sh ;  less i.sh", 1.2, "0.2", "green", w=13.4, h=0.5, hot=["0.2"])], "red",
    ("Many pages say, curl, pipe, bash. May I do that? |You know it from lesson eighteen. You run something that you haven't read. |Save it first, read it, then run it.", "")),
  ("The certificate is wrong. Take -k?", [T("-k = don't check who it is", 0, 2.8, "0.1", 0.75, "red", mono=True), T("maybe your clock is wrong", 0, 1.4, "0.2", 0.6, "amber"), T("never in a script", 0, 0.2, "0.3", 0.55, "red")], "amber",
    ("Curl says, the certificate is wrong. In a forum, they say, take K. |K means, don't check who it is. Then everybody can be in the middle. |Look for the reason. Often, it's only a wrong clock. |And never put it into a script.", "")),
  ("The address has a & and it breaks", [row('curl "https://site.org/?a=1&b=2"', 2.8, "0.2", "green", w=11.6, h=0.55, hot=["0.2"]), T("& means something to the shell", 0, 1.3, "0.1", 0.6, "red")], "blue",
    ("My address has an and sign, and strange things happen. |The shell takes this sign for itself, you know it from the processes. |So always put an address into quotation marks.", "")),
  ("Can a website see that it is curl?", [row("User-Agent: curl/8.5.0", 2.8, "0.1", "amber", w=9.4, h=0.6, hot=["0.1"]), T("yes. it says so itself", 0, 1.4, "0.1", 0.6, "soft", d=10), T("so logs show robots, if they don't lie", 0, 0.2, "0.2", 0.52, "red")], "violet",
    ("Can a website see that I use curl? |Yes, it says so itself, in every question. |So you find many robots in a log. But everybody can write another name there, so don't trust it.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("502", 0, 2.8, "0", 1.3, mono=True, until="1.0"), T("a 5: the server's side is broken", 0, 0.8, "0.1", 0.8, "red", until="1.0"),
    T("does the page exist? without loading it", 0, 2.8, "1", 0.75, until="2.0"), B("$ curl -I https://site.org/page", 0, 0.8, "1.1", (12.4, 1.4, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    T("tool.zip has 162 bytes", 0, 2.8, "2", 0.85), T("a sign, not the file: add -L", 0, 0.8, "2.1", 0.85, "green")]),
  "Your turn. Question one. The answer is five hundred and two. Whose fault is it? |A five, so something on the side of the server is broken. Not you.",
  "Question two. You want to know if a page exists, without loading it. |Curl, with a big I.",
  "Question three. Your program should be big, but the file has only one hundred and sixty two bytes. What happened? |You've saved the sign, and not the file. Add a big L.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="curl", color="blue", at="0.1", lines=["talk to a server,", "see everything"]), dict(big="200 404", color="amber", at="0.2", lines=["the number tells", "whose fault"]), dict(big="wget -c", color="violet", at="0.3", lines=["big files,", "bad lines"]), dict(big="sha256", color="green", at="0.4", lines=["is it really", "this file?"])]),
  "Let us put it together. |With curl, you talk to a server, and see everything. |The number in front tells you whose fault it is. |W get brings big files, over bad lines. |And S H A tells you if it's really this file.",
  "Now ask three of your favourite websites, only for the first lines. Which one doesn't answer with two hundred, and why?")
L.scene("end", "", dict(type="end", next="The firewall: ufw and nftables"),
  "You can ask every server in the world now. But the others can also ask yours, on every door that's open. Who decides who may come in? A guard with a list. That's the next video. See you there.")
L.save()
