"""Reels for Networking 06, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 6, "mac address", c="nw")
L = reel(1, "Your phone lies about its number", "Private wifi address.", "Your phone LIES to every wifi")
L.scene("a", "A new name every time", dict(type="stage", acc="red", items=[M("phone", 0, 3.1, "0", 0.7), rw("cafe   7a:31:c9:..", 0.7, "0.1", "amber", w=8.6, h=0.62), rw("home   2e:90:1b:..", -0.6, "0.1", "amber", w=8.6, h=0.62, d=18), rw("real   (secret)", -1.9, "0.2", "red", w=8.6, h=0.62, hot=["0.2"]), T("nobody can follow you", 0, -3.6, "1.0", 0.75, "green")]),
  "|In the cafe, it says one number, at home another one. |The real number from the factory, it tells nobody! Because in the past, shops had sensors that wrote it down. They knew, this phone was here on Monday, and stood at the shoes for twelve minutes.",
  "|Now the shop sees thousands of phones, but never the same one twice.")
END(L, "Leave the private address on.", "A new number,", "every wifi")
L = reel(2, "Spot a fake MAC address with one digit", "Second sign 2, 6, a, e.", "One digit reveals a fake MAC address")
L.scene("a", "Look at the second sign", dict(type="stage", acc="amber", items=[rw("3c:22:fb:4a:91:0e", 3.4, "0.1", "blue", w=8.8, h=0.72), T("c = from the factory", 0, 2.2, "0.1", 0.62, "blue"), rw("7a:31:c9:05:4e:d2", 0.5, "0.2", "red", w=8.8, h=0.72, hot=["0.2"]), T("a = invented", 0, -0.7, "0.2", 0.62, "red"), T("2  6  a  e", 0, -2.4, "1.0", 1.3, "amber", mono=True), T("= made up by the device", 0, -3.6, "1.0", 0.6, "soft")]),
  "|This one has a C in the second place. It comes from the factory, and the first three pairs tell you the maker. |This one has an A. It was invented by the device itself.",
  "|Remember four signs. Two, six, A, and E. If one of them stands in the second place, the address is made up. That's allowed, there's even a special bit for it. Phones do it, virtual machines do it, and containers, too.")
END(L, "Two, six, A, E.", "2, 6, a, e", "= made up")
L = reel(3, "Your MAC filter protects nothing", "Why a name is not a lock.", "This wifi setting does NOTHING")
L.scene("a", "The MAC filter", dict(type="stage", acc="red", items=[B("only my 5 devices", 0, 3.6, "0.1", (8.4, 1.2, 0.9), "amber", h=0.65), T("the list flies through the air", 0, 2.3, "0.1", 0.58, "red", d=20), rw("ip link set eth0 address", 0.8, "0.2", "blue", w=9.0, h=0.5), T("one minute, and I am on the list", 0, -0.4, "0.2", 0.56, "red", d=14), T("a name is not a proof", 0, -1.9, "0.3", 0.75, "amber"), T("long password, WPA2 or WPA3", 0, -3.5, "1.0", 0.6, "green")]),
  "|The router lets in only the devices on its list. But in wifi, these numbers fly through the air, and everybody near you can read them. |And changing your own number takes one minute. |So it's like a guard who only asks for the name, and never for the passport.",
  "|What really protects you is a long password, with W P A two, or three.")
END(L, "A filter is not a lock.", "Long password", "beats the filter")
L = reel(4, "Find the unknown device in your wifi", "Maker, mask, switch off.", "Unknown device in your wifi? Do this")
L.scene("a", "Three steps", dict(type="stage", acc="green", items=[*[B(t, 0, 3.4 - i * 1.95, a, (8.6, 1.65, 0.9), c, h=0.6, subh=0.75, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("1  who made it?", "the first three pairs", "0.1", "blue"), ("2  is it a mask?", "second sign 2, 6, a, e", "0.2", "amber"), ("3  phones off, one by one", "which line disappears?", "0.3", "green")])], T("still there? new password", 0, -3.4, "1.0", 0.68, "red")]),
  "|First, the maker. Search for the first three pairs on the internet. Raspberry Pi, or a T V company? |Second, the second sign. If it's a two, a six, an A, or an E, it's probably only a phone with a mask. |Third, turn your phones off, one by one, and look which line disappears.",
  "|Is one left that nobody knows? Then change the wifi password.")
END(L, "Stay calm, and look.", "Maker, mask,", "off and on")
L = reel(5, "The address that everybody must read", "ff:ff:ff:ff:ff:ff.", "This address reaches EVERY device")
L.scene("a", "All ones", dict(type="stage", acc="violet", items=[rw("ff:ff:ff:ff:ff:ff", 3.5, "0.1", "violet", w=9.0, h=0.78, hot=["0.1"]), *[W([[0, 2.8, 0], [x * 0.5, 2.2, 0.1], [x, 1.7, 0]], "0.1", "violet", d=i * 6) for i, x in enumerate([-3.2, 0, 3.2])], *[M("mon", x, 0.9, "0.1", 0.72, d=i * 6) for i, x in enumerate([-3.2, 0, 3.2])], T("hello, is there a printer?", 0, -0.7, "0.2", 0.62, "white"), B("router: stop", 0, -2.5, "1.0", (7.0, 1.3, 0.9), "red", h=0.7, hot=["1.0"])]),
  "|F F, six times. Every bit is a one, and every device in your network must read it. It's called a broadcast. |Your computer uses it all the time. Is there a printer? Who has this address?",
  "|But it ends at the router. Imagine it didn't! Then every question from every home in the world would arrive at your door.")
END(L, "A shout in the room, not in the street.", "Broadcast:", "ends at the router")
L = reel(6, "What is really in an Ethernet frame", "To, from, type, content, check.", "What your network cable REALLY carries")
L.scene("a", "One frame", dict(type="stage", acc="green", items=[*[B(t, 0, 3.8 - i * 1.4, a, (8.4, 1.2, 0.9), c, h=0.62, hot=[a], d=k) for i, (t, a, c, k) in enumerate([("to:  6 bytes", "0.1", "blue", 0), ("from:  6 bytes", "0.1", "blue", 18), ("type:  2 bytes", "0.2", "violet", 0), ("the packet:  up to 1500", "0.2", "green", 24), ("check:  4 bytes", "0.3", "amber", 0)])], T("one bit wrong? thrown away", 0, -3.5, "1.0", 0.65, "red")]),
  "|First, who should take it, and who has sent it. |Then a small number, what kind of thing is inside, and the packet itself. |And at the end, a check number. The sender has calculated it from all the bits.",
  "|The receiver calculates it again. If only one single bit was changed by noise, the numbers aren't the same, and the frame's thrown away. Without any message!")
END(L, "To, from, type, content, check.", "One frame,", "five parts")
