"""Reels for Networking 08, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 8, "arp", c="nw")
L = reel(1, "The shout before every connection", "ARP in 42 bytes.", "Your computer SHOUTS before it can talk")
L.scene("a", "42 bytes", dict(type="stage", acc="amber", items=[*[M("mon", -3.3 + i * 2.2, 3.3, "0", 0.55, d=i * 5) for i in range(4)], T("to everybody", 0, 2.1, "0.1", 0.55, "soft"), rw("who has .12? tell .11", 1.0, "0.1", "amber", w=9.0, h=0.58, hot=["0.1"]), T("to one", 0, -0.4, "0.2", 0.55, "soft"), rw(".12 is at 02:..:12", -1.5, "0.2", "green", w=9.0, h=0.58, hot=["0.2"]), T("ARP: IP in, MAC out", 0, -3.4, "1.0", 0.75, "white")]),
  "|It asks all devices in the network. Who has number twelve? Tell number eleven. Everybody must read it. |And only one of them answers. That's me, and here's my MAC address!",
  "|It's called A R P. An I P address goes in, a MAC address comes out. It takes less than a thousandth of a second. And without it, no page, no printer, and no game would work.")
END(L, "A shout, and a whisper.", "Who has it?", "Me!")
L = reel(2, "Why the first ping is slower", "The ARP table.", "Why is the FIRST ping always slower?")
L.scene("a", "Measured", dict(type="stage", acc="green", items=[rw("1st ping   0.525 ms", 3.4, "0.1", "amber", w=8.8, h=0.65, hot=["0.1"]), rw("2nd ping   0.053 ms", 2.0, "0.1", "green", w=8.8, h=0.65, d=24), T("10 times faster", 0, 0.6, "0.1", 0.85, "green", d=40), T("the shout is missing", 0, -0.8, "0.2", 0.65, "white"), rw("ip neigh", -2.1, "0.3", "blue", w=6.4, h=0.7), T("Windows: arp -a", 0, -3.6, "1.0", 0.62, "soft")]),
  "|The first one needed half a millisecond. The second one was ten times faster! |Before the first one, my computer had to shout, who has this address? |Then it wrote the answer into a small table. The second time, it already knew.",
  "|You can look into this table. On Windows and Mac, type A R P, minus A. You'll see everybody your computer has talked to.")
END(L, "Ask once, then remember.", "First ask,", "then remember")
L = reel(3, "INCOMPLETE: find the fault in 5 seconds", "Cable or firewall?", "Ping fails? This word tells you why")
L.scene("a", "Two answers", dict(type="stage", acc="red", items=[rw("ip neigh", 3.8, "0.1", "blue", w=6.4, h=0.7), rw(".77   INCOMPLETE", 2.1, "0.2", "red", w=8.8, h=0.65, hot=["0.2"]), T("nobody answered", 0, 1.0, "0.2", 0.6, "red"), T("look at the cable", 0, 0.2, "0.2", 0.6, "white", d=14), rw(".12   02:..:12", -1.4, "0.3", "amber", w=8.8, h=0.65, hot=["0.3"]), T("it is there!", 0, -2.5, "0.3", 0.6, "green"), T("look at the firewall", 0, -3.3, "0.3", 0.6, "white", d=14)]),
  "|Ping first, and then type I P neigh. |If it says, incomplete, nobody has answered the shout. The device is off, the cable's out, or it's in another network. |But if you see a MAC address, the device is there! Then it's mostly a firewall that doesn't like your ping.",
  "So one word tells you where to look. Under the desk, or in the settings.")
END(L, "Incomplete? Cable. A MAC? Firewall.", "No MAC: cable", "MAC: firewall")
L = reel(4, "Works, works not, works again", "Two devices with one IP address.", "Printer works, then not, then works?")
L.scene("a", "One address, two devices", dict(type="stage", acc="amber", items=[B("printer  .50", 0, 3.5, "0.1", (8.0, 1.2, 0.9), "blue", h=0.65), B("new laptop  .50", 0, 2.0, "0.1", (8.0, 1.2, 0.9), "red", h=0.65, d=18), T("both say: me!", 0, 0.6, "0.2", 0.75, "red"), rw("arping -D -I eth0 ...50", -0.9, "0.3", "green", w=9.0, h=0.52, hot=["0.3"]), T("answer = already taken", 0, -2.1, "0.3", 0.58, "amber", d=16), T("let DHCP give the numbers", 0, -3.7, "1.0", 0.62, "green")]),
  "|Somebody has given their laptop an address by hand. Number fifty. But the printer had it already! |Now both of them answer, me. And the frames go once here, and once there. |With this command, you can ask, does anybody have this address? If an answer comes, it's taken.",
  "|And the best way is, don't type addresses by hand. Let a service give them out.")
END(L, "On and off? Check for a double address.", "On, off, on?", "double address")
L = reel(5, "Nobody can hide in your network", "ARP scan of your own network.", "No device can HIDE from this question")
L.scene("a", "254 questions", dict(type="stage", acc="green", items=[rw("who has .1  .2  .3 ...", 3.6, "0.1", "amber", w=9.0, h=0.58, hot=["0.1"]), *[rw(t, 2.1 - i * 1.15, "0.2", c, w=8.0, h=0.56, d=i * 8) for i, (t, c) in enumerate([(".1    router", "green"), (".12   laptop", "green"), (".13   TV", "green"), (".14   ???", "red")])], T("silent = cannot talk at all", 0, -2.6, "0.3", 0.58, "white"), T("only your own network", 0, -3.9, "1.0", 0.68, "green")]),
  "|The computer asks for every single address. Who has number one? Who has number two? |A few seconds later, you've got a list of everything that's connected. |A device can ignore a ping. But if it doesn't answer to this question, it can't talk with anybody. So it has to say, me.",
  "|Do it only in your own network, or with permission.")
END(L, "You can only protect what you know.", "Know it,", "then protect it")
L = reel(6, "Why ARP believes everybody", "A protocol made for friends, 1982.", "This 1982 rule still runs in your home")
L.scene("a", "Made for friends", dict(type="stage", acc="red", items=[T("who has .1?", 0, 3.9, "0.1", 0.75, "amber"), B("router:  me!", 0, 2.5, "0.1", (8.0, 1.2, 0.9), "green", h=0.65, d=14), B("a stranger:  me!", 0, 1.0, "0.2", (8.0, 1.2, 0.9), "red", h=0.65, hot=["0.2"]), T("no password, no signature", 0, -0.5, "0.2", 0.62, "red", d=16), T("1982: one room, only friends", 0, -2.0, "0.3", 0.6, "soft"), T("so: https, always", 0, -3.7, "1.0", 0.85, "green")]),
  "|Your computer asks, who has number one? And the router says, me. |But if a stranger says, me, your computer believes that, too! Nobody asks for a proof. |In nineteen eighty two, a network was one room, with people who knew each other. The rule was made for friends.",
  "|Today, you sit in a cafe with strangers. That's why H T T P S is so important. It asks for a proof.")
END(L, "Old rules trust, new rules check.", "ARP trusts,", "https checks")
