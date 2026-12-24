"""Reels for Networking 03, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 3, "network packets", c="nw")
L = reel(1, "Your photo travels in 700 pieces", "Packet switching.", "Your photo is cut into 700 pieces")
L.scene("a", "I recorded it", dict(type="stage", acc="amber", items=[B("photo", 0, 3.6, "0", (5.4, 1.5, 0.9), "blue", h=0.75, subh=0.75, sub="1,000,000 bytes"), down(0, 2.7, 2.0, "0.1"), *[B("", -3.9 + (i % 14) * 0.6, 1.6 - (i // 14) * 0.6, "0.1", (0.48, 0.44, 0.5), "amber", d=i // 2) for i in range(70)], T("about 700 packets", 0, -1.8, "0.1", 0.8, "amber", d=36), T("others can go in between", 0, -3.5, "1.0", 0.65, "green")]),
  "|I sent it from one computer to another, and recorded the cable. About seven hundred small packets went through, one after the other. And on the other side, the photo was perfect again.",
  "|Why so complicated? Because all of us share one road. If your photo went as one long train, everybody else would've to wait. But between small pieces, others can go through.")
END(L, "Small pieces share the road.", "Cut it,", "share the road")
L = reel(2, "What is written on a packet?", "The header: from, to, port, number.", "What's written on every internet packet?")
L.scene("a", "The envelope", dict(type="stage", acc="blue", items=[*[B(t, 0, 3.6 - i * 1.7, a, (8.4, 1.5, 0.9), c, h=0.6, subh=0.75, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("from, to", "10.0.0.2 -> 10.0.0.1", "0.1", "blue"), ("which door", "80 = website", "0.1", "amber"), ("which piece", "number 412", "0.2", "violet"), ("the piece itself", "up to 1448 bytes", "0.2", "green")])], T("header outside, payload inside", 0, -3.6, "1.0", 0.58, "white")]),
  "|First, who sends it, and who gets it. Then, for which door it is, on the computer. |Then the number of the piece, so that the other side can put them in order. And inside, there's the piece itself.",
  "|The outside is called the header, the inside is the payload. And even if the inside is encrypted, the outside can be read by everybody on the way.")
END(L, "Every packet has its own envelope.", "Header", "plus payload")
L = reel(3, "Why robot voices happen in calls", "Lost packets: calls skip, downloads repeat.", "Why your voice turns into a ROBOT")
L.scene("a", "A lost packet", dict(type="stage", acc="blue", items=[*[B(t, -3.3 + i * 1.65, 3.4, "0.1", (1.45, 1.1, 0.8), c, h=0.8, d=i * 6) for i, (t, c) in enumerate([("1", "green"), ("2", "green"), ("", "red"), ("4", "green"), ("5", "green")])], T("piece 3 is lost", 0, 2.1, "0.1", 0.65, "red", d=30), B("video call: forget it", 0, 0.4, "0.2", (8.4, 1.3, 0.8), "blue", h=0.6, hot=["0.2"]), T("too late = useless", 0, -0.7, "0.2", 0.55, "soft", d=10), B("download: again, please", 0, -2.3, "1.0", (8.4, 1.3, 0.8), "green", h=0.6, hot=["1.0"]), T("every byte must be right", 0, -3.4, "1.0", 0.55, "soft", d=10)]),
  "|Your voice is cut into packets, about fifty in a second. Some of them get lost on the way. |And a call can't wait for them. A word that comes half a second later is useless. So the app guesses the missing piece, and that sounds like a robot.",
  "|A download does it in the other way. It asks for the piece again, until everything's right.")
END(L, "A call forgets, a download repeats.", "Robot voice?", "lost packets")
L = reel(4, "Small pages work, big pages hang", "MTU problems with a VPN.", "VPN connected, but big websites hang?")
L.scene("a", "One number too big", dict(type="stage", acc="violet", items=[T("the road: 1500", 0, 4.0, "0.1", 0.7, "soft"), B("full packet 1500", -0.9, 2.7, "0.1", (6.4, 1.2, 0.8), "blue", h=0.56), B("+ VPN", 3.4, 2.7, "0.2", (2.0, 1.2, 0.8), "violet", h=0.5), T("too big!", 0, 1.3, "0.2", 1.0, "red", d=12), T("small packets: fit", 0, 0.0, "0.3", 0.62, "green"), T("login works, big page hangs", 0, -1.0, "0.3", 0.55, "amber", d=10), rw("MTU 1400", -3.0, "1.0", "green", w=6.0, h=0.85, hot=["1.0"])]),
  "|The biggest packet on most roads has fifteen hundred bytes. |A V P N puts every packet into a second envelope. So a full one becomes too big, and it's thrown away. |But small packets still fit. That's why the login works.",
  "|The repair is one number. Tell the V P N to make smaller packets, for example fourteen hundred.")
END(L, "Small works, big hangs? It's the M T U.", "Think of", "the MTU")
L = reel(5, "Finding a thief without reading a single message", "Flow data: who, when, how much.", "Caught a thief without reading one message")
L.scene("a", "Only the outside", dict(type="stage", acc="red", items=[*[rw(t, 3.8 - i * 1.15, "0.1", "steel", w=9.0, h=0.5, d=i * 8) for i, t in enumerate(["09:12  mail     2 MB", "10:05  web      8 MB", "11:40  video  300 MB"])], rw("03:12  ???     40 GB", 0.2, "0.2", "red", w=9.0, h=0.56, hot=["0.2"]), T("encrypted, but visible:", 0, -1.4, "1.0", 0.58, "soft"), T("who, when, how much", 0, -2.5, "1.0", 0.8, "amber", d=8)]),
  "|Look at this list. It's an example. A mail, a website, a video. All normal. |But here, at twelve past three in the night, a server sends forty gigabytes to an address that nobody knows!",
  "|All of it is encrypted. And still, you've found it. Because on the outside of the packets, everybody can read, who, when, and how much. That's called flow data.")
END(L, "The envelope tells a lot.", "Who, when,", "how much")
L = reel(6, "The man who invented the word packet", "Donald Davies and Paul Baran.", "Who invented the internet packet?")
L.scene("a", "One idea, two people", dict(type="stage", acc="violet", items=[M("person", -2.4, 2.8, "0.1", 1.05, "blue"), T("Paul Baran", -2.4, 0.9, "0.1", 0.55, "blue"), T("America", -2.4, 0.2, "0.1", 0.45, "soft"), M("person", 2.4, 2.8, "0.2", 1.05, "green"), T("Donald Davies", 2.4, 0.9, "0.2", 0.55, "green"), T("Britain", 2.4, 0.2, "0.2", 0.45, "soft"), T("message block", -2.4, -1.0, "0.1", 0.5, "soft", d=14), T("packet", 2.4, -1.0, "0.2", 0.85, "green", d=14), T("the same idea", 0, -2.8, "1.0", 0.8, "amber")]),
  "|In America, Paul Baran wanted a network that still works, when parts of it are destroyed. He cut the messages into blocks. |In Britain, Donald Davies wanted computers to share one line. He had the same idea, and looked for a word that works in many languages. Packet!",
  "|They didn't know each other. And today, every device on earth uses their idea.")
END(L, "A good idea often comes twice.", "Two people,", "one idea")
