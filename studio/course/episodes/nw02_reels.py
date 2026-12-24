"""Reels for Networking 02, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 2, "how websites work", c="nw")
L = reel(1, "7 steps in one click", "From the name to the picture.", "7 things happen when you press Enter")
L.scene("a", "Seven steps", dict(type="stage", acc="green", items=[*[rw(t, 4.0 - i * 1.13, a, c, w=8.6, h=0.56, d=k * 9) for i, (t, a, k, c) in enumerate([("1  the name", "0.1", 0, "blue"), ("2  the number: DNS", "0.1", 1, "blue"), ("3  out of the door", "0.1", 2, "amber"), ("4  hello, hello: TCP", "0.2", 0, "amber"), ("5  a secret: TLS", "0.2", 1, "violet"), ("6  the question: HTTP", "1.0", 0, "green"), ("7  the picture", "1.0", 1, "green")])]]),
  "|Your computer takes the name, asks the phone book of the internet for the number, and sends everything to the router. |At the server, it says hello, and the two agree on a secret key.",
  "|And only now comes the real question, may I have this page? Your browser gets the text, asks for all the pictures, and paints it.")
END(L, "Seven steps, less than one second.", "7 steps,", "one click")
L = reel(2, "The day Facebook disappeared", "4 October 2021: DNS and BGP.", "Why Facebook vanished for 6 hours")
L.scene("a", "4 October 2021", dict(type="stage", acc="red", items=[B("where is Facebook?", 0, 3.6, "0.1", (8.4, 1.2, 0.8), "blue", h=0.62), down(0, 2.9, 2.1, "0.1", "red"), B("DNS: no answer", 0, 1.4, "0.1", (8.4, 1.2, 0.8), "red", h=0.65, hot=["0.1"]), T("servers: still running", 0, -0.1, "0.2", 0.65, "green"), T("almost 6 hours", 0, -1.6, "0.3", 1.0, "amber"), T("no number, no way", 0, -3.4, "1.0", 0.8, "white")]),
  "|A wrong command had cut the connections between the data centers. And then, their own D N S servers told the internet, don't come to us any more. |Most computers were still running. But nobody could ask for the way. |It took almost six hours.",
  "|Imagine a big shop, and all the signs in the city are gone.")
END(L, "Without the number, there's no way.", "No DNS,", "no website")
L = reel(3, "How a cafe catches your phone", "Captive portals: 204 and 302.", "How does cafe wifi show a login page?")
L.scene("a", "A small trick", dict(type="stage", acc="amber", items=[M("phone", 0, 3.0, "0", 0.75), down(0, 1.3, 0.5, "0.1", "blue"), T("test page?", 2.0, 0.9, "0.1", 0.6, "blue"), rw("expected: 204, empty", -0.4, "0.1", "green", w=8.6, h=0.58), rw("got: 302, go to login", -1.7, "0.2", "red", w=8.6, h=0.58, hot=["0.2"]), T("somebody stands between", 0, -3.4, "1.0", 0.68, "amber")]),
  "|Your phone asks a small test page. The right answer is empty, with the number two hundred and four. |But the wifi catches the question, and answers itself. Please go to my login page! The phone sees that this is wrong, and shows it to you.",
  "|And did you notice something? The owner of the wifi stands between you and the internet.")
END(L, "In a strange wifi, look for the lock.", "Strange wifi?", "look for https")
L = reel(4, "What the lock in the browser really means", "TLS protects the way, not the shop.", "The lock does NOT mean the site is safe")
L.scene("a", "The lock", dict(type="stage", acc="violet", items=[M("lock", 0, 2.8, "0", 2.2, "green"), T("the way is closed", 0, 0.7, "0.1", 0.8, "green"), T("nobody can read along", 0, -0.3, "0.1", 0.6, "soft", d=12), T("the shop is honest?", 0, -1.8, "0.2", 0.8, "red"), T("the lock doesn't know", 0, -2.8, "0.2", 0.6, "soft", d=12), T("read the name", 0, -4.0, "1.0", 0.75, "amber")]),
  "|The lock says, your connection is encrypted. In the cafe, nobody can read along. |But a thief can get a lock for their website, too. It costs nothing, and takes a few minutes. Then the way to the thief is very safe!",
  "|So don't look only at the lock. Read the name in the address, letter by letter.")
END(L, "A safe way can lead to a thief.", "Lock = way", "not honesty")
L = reel(5, "404 is good news", "What an error number tells you.", "Error 404 is actually GOOD news")
L.scene("a", "What it tells you", dict(type="stage", acc="green", items=[T("404", 0, 3.2, "0", 2.0, "amber"), *[rw(t, 1.2 - i * 1.05, "0.1", "green", w=8.2, h=0.56, d=i * 7) for i, t in enumerate(["DNS       works", "way       works", "TCP, TLS  works"])], rw("this page is missing", -2.2, "0.2", "amber", w=8.2, h=0.56, hot=["0.2"]), T("500: the server is ill", 0, -3.8, "1.0", 0.68, "red")]),
  "|Your computer has found the number, the way, and the door. The server is alive, and it has answered you. |Only this one page doesn't exist. Perhaps you've typed it wrong, or it has moved.",
  "|If you see five hundred, the server itself has a problem, and you can only wait. And if nothing comes at all, look at your own connection first.")
END(L, "An error number is an answer.", "404?", "the server lives")
L = reel(6, "Find out why a website is slow", "F12, Network: look where the time goes.", "Website slow? Press this key")
L.scene("a", "Press F12", dict(type="stage", acc="blue", items=[T("F12, then Network", 0, 4.0, "0.1", 0.75, "white"), *[T(t, -3.0, 2.6 - i * 1.0, "0.1", 0.52, "soft", d=i * 6) for i, t in enumerate(["DNS", "connect", "secret", "waiting"])], *[B("", x + w / 2, 2.6 - i * 1.0, a, (w, 0.6, 0.6), c, d=i * 6) for i, (x, w, a, c) in enumerate([(-1.4, 0.3, "0.1", "blue"), (-1.1, 0.4, "0.1", "amber"), (-0.7, 0.5, "0.1", "violet"), (-0.2, 4.4, "0.2", "red")])], T("1.8 seconds", 0, -1.6, "0.2", 0.9, "red", d=10), T("the server thinks", 0, -2.6, "0.2", 0.65, "amber", d=16), T("not your wifi", 0, -3.9, "1.0", 0.75, "green")]),
  "|Choose network, load the page again, and click on the first line. Here's an example. The number, the connection, the secret, all fast. |But then, waiting, one point eight seconds! The server has your question, and thinks.",
  "|So it isn't your wifi, and not the cable. Now you can tell the right person.")
END(L, "Don't guess, look where the time goes.", "Don't guess", "measure")
