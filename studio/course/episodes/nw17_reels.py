"""Reels for Networking 17, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 17, "routing", c="nw")
L = reel(1, "No router knows the whole way", "Hop by hop.", "NO router knows the way to Japan")
L.scene("a", "Only the next step", dict(type="stage", acc="blue", items=[*[B(t, 0, 3.6 - i * 1.6, "0.1" if i < 2 else "0.2", (8.6, 1.35, 0.9), c, h=0.62, subh=0.78, sub=u, d=(i % 2) * 34) for i, (t, u, c) in enumerate([("R1", "for this: go to R2", "blue"), ("R2", "for this: go to R4", "blue"), ("R4", "it lives in my street!", "blue"), ("the server", "arrived after 4 steps", "green")])], T("like signs on the motorway", 0, -3.6, "1.0", 0.62, "amber")]),
  "|I built a small internet with four routers. My packet comes to the first one. It says, I don't know the way, but go to R two. R two says, go to R four. |And R four says, oh, this one lives in my street! And there's the server.",
  "|It's like the signs on the motorway. There's no sign with every street in Tokyo, only, airport, this way. And at the airport, there are new signs.")
END(L, "One look, one step, and it arrives.", "Not the way,", "only the next step")
L = reel(2, "I sent a packet into a circle", "Routing loop and TTL.", "1 packet, seen 47 TIMES. A routing loop")
L.scene("a", "Two routers disagree", dict(type="stage", acc="red", items=[B("R1", -2.6, 3.4, "0", (3.2, 1.4, 0.9), "blue", h=0.8), B("R2", 2.6, 3.4, "0", (3.2, 1.4, 0.9), "blue", h=0.8), T("go to R2!    go to R1!", 0, 1.9, "0.1", 0.62, "amber"), T("47", 0, 0.1, "0.2", 1.9, "red"), T("times on one cable", 0, -1.2, "0.2", 0.6, "soft", d=10), rw("Time to live exceeded", -2.4, "0.3", "green", w=8.8, h=0.56), T("the counter saved us", 0, -4.0, "1.0", 0.7, "white")]),
  "|R one says, go to R two. And R two says, go to R one. Like in a bad office! |I listened on the cable between them. This one ping came by forty seven times. |And then, a router threw it away. Time to live exceeded.",
  "|Every packet has a counter, and every router takes one away. At zero, it's over. Without this counter, the packet would run forever, and with a few thousand of them, nothing would work any more.")
END(L, "Every circle has an end.", "TTL:", "the counter")
L = reel(3, "The most exact route wins", "Longest prefix match, tested.", "This ONE rule decides where your data goes")
L.scene("a", "My test with two servers", dict(type="stage", acc="amber", items=[*[B(t, 0, 3.4 - i * 2.0, f"0.{i + 1}", (8.8, 1.6, 0.9), c, h=0.66, mono=True, subh=0.8, sub=u, hot=[f"0.{i + 1}"]) for i, (t, u, c) in enumerate([("203.0.112.0/22", "way A: the right server", "green"), ("203.0.113.0/24", "way B: the wrong server!", "red"), ("203.0.113.0/25", "way A: right again", "green")])], T("exact beats big", 0, -2.7, "1.0", 0.9, "white"), T("the order does not matter", 0, -3.8, "1.0", 0.56, "soft", d=20)]),
  "|First, one line for a thousand addresses. The right server answers. |Then I add a line for a smaller part, over way B. And at once, the wrong server answers! |So I add an even smaller one. And the right one's back.",
  "|The most exact line always wins. The sign, city centre, beats the sign, all directions. And it doesn't matter, which one stands on top. This rule is used in every router in the world.")
END(L, "If two lines fit, the exact one wins.", "Exact", "beats big")
L = reel(4, "I cut the cable, and it still works", "Metric and backup route.", "I CUT the cable. The internet stayed ON")
L.scene("a", "Two ways", dict(type="stage", acc="green", items=[B("over R2:  10", 0, 3.4, "0.1", (8.4, 1.4, 0.9), "green", h=0.72), B("over R3:  20", 0, 1.7, "0.1", (8.4, 1.4, 0.9), "blue", h=0.72, d=20), T("smaller = better", 0, 0.5, "0.1", 0.56, "soft", d=34), T("R2: cut", 0, -0.7, "0.2", 0.85, "red"), T("R3 takes over", 0, -1.9, "0.2", 0.85, "green", d=30), T("tested? then it is real", 0, -3.8, "1.0", 0.68, "amber")]),
  "|My router has two ways to the same server. One with the number ten, and one with the number twenty. The smaller one's better. |Now I cut the good one. Its line disappears from the list, the second one takes over, and the server answers again.",
  "|But please, test it! Pull the plug once, on a quiet evening. Many companies only find out on the bad day, that their second line doesn't work at all.")
END(L, "Two ways, and one of them may break.", "Test the", "second way")
L = reel(5, "Your laptop takes the dead cable", "ip route get.", "WiFi works, but still no internet? Look here")
L.scene("a", "Two doors", dict(type="stage", acc="red", items=[B("cable:  100", 0, 3.4, "0.1", (8.4, 1.4, 0.9), "red", h=0.72, sub="no internet behind it", subh=0.72), B("wifi:  600", 0, 1.7, "0.1", (8.4, 1.4, 0.9), "green", h=0.72, sub="works fine", subh=0.72, d=24), T("100 wins. bad luck!", 0, 0.3, "0.2", 0.75, "amber"), rw("ip route get 9.9.9.9", -1.3, "0.3", "blue", w=9.0, h=0.6, hot=["0.3"]), T("shows the real way", 0, -2.3, "0.3", 0.56, "soft"), T("pull the cable out", 0, -3.9, "1.0", 0.8, "green")]),
  "|Your laptop has two doors. The cable with the number one hundred, and the wifi with six hundred. But behind the cable, there's no internet! |The laptop doesn't care. The smaller number wins. |With I P route get, you can see which way it really takes.",
  "|So pull the cable out, and it works. It looks like magic. But you've only deleted one line from the routing table, by hand.")
END(L, "The smaller number wins, even if it's dead.", "Ask it:", "ip route get")
L = reel(6, "The letter stays, the envelope changes", "IP versus MAC on the way.", "IP or MAC: which one CHANGES on the way?")
L.scene("a", "On every step", dict(type="stage", acc="violet", items=[rw("to 203.0.113.80", 3.6, "0.1", "green", w=8.8, h=0.68), T("the letter: stays the same", 0, 2.6, "0.1", 0.58, "green"), *[rw(t, 1.0 - i * 1.1, "0.2", "amber", w=8.8, h=0.56, d=i * 20) for i, t in enumerate(["you     -> router 1", "router 1 -> router 2", "router 2 -> server"])], T("the envelope: new each time", 0, -2.3, "0.2", 0.58, "amber", d=60), T("a server never sees your MAC", 0, -4.0, "1.0", 0.6, "white")]),
  "|On the letter, there's the address of the server. It stays the same, from your home to Japan. |But around it, there's an envelope with a MAC address. And that's only for the next step. Every router takes a new one.",
  "|So a server in Japan never sees your MAC address. It ends at your router. So which address changes on the way? They love this question in interviews!")
END(L, "The letter stays, the envelope changes.", "IP: to the end", "MAC: one step")
