"""Reels for Networking 12, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 12, "vlan", c="nw")
L = reel(1, "Hacked through a fish tank", "The casino story.", "A casino was hacked through its FISH TANK")
L.scene("a", "One network for all", dict(type="stage", acc="blue", items=[B("fish tank, online", 0, 3.6, "0.1", (8.4, 1.2, 0.9), "blue", h=0.62), down(0, 2.9, 2.1, "0.1", "red", d=20), B("the list of rich guests", 0, 1.4, "0.1", (8.4, 1.2, 0.9), "amber", h=0.58, d=26), T("out through the fish tank", 0, 0.0, "0.2", 0.65, "red"), T("missing: a wall", 0, -1.7, "0.3", 0.95, "green"), T("things: their own network", 0, -3.6, "1.0", 0.65, "white")]),
  "|A fish tank with a thermometer on the internet. Attackers got into it, and found the list of the rich guests. |Then they pulled the data out, through the fish tank! |But the thermometer wasn't the real mistake. A thermometer should never have been able to see that list.",
  "|So things get their own network. Then an attacker is alone with the fish.")
END(L, "You decide how far they get.", "Things apart,", "data apart")
L = reel(2, "One switch, four networks", "VLANs in one minute.", "How ONE switch becomes FOUR networks")
L.scene("a", "Walls inside", dict(type="stage", acc="green", items=[*[B(t, 0, 3.8 - i * 1.3, "0.1", (8.4, 1.1, 0.9), c, h=0.6, d=i * 9) for i, (t, c) in enumerate([("10  office", "blue"), ("20  cash desks", "green"), ("30  guests", "amber"), ("40  cameras", "violet")])], rw("before:  1 received", -1.6, "0.2", "amber", w=8.4, h=0.58, hot=["0.2"]), rw("after:   0 received", -2.8, "0.2", "green", w=8.4, h=0.58, d=36), T("same box, same cables", 0, -4.2, "1.0", 0.65, "white")]),
  "|You tell the switch, these sockets belong to number ten, and those to number twenty. Now it's like four switches in one box. |I've tried it. Before, my ping arrived. After it, zero! Not even the first shout came through.",
  "|It's called a V LAN, a virtual network. The same box, and the same cables, but with walls inside. You don't have to buy anything new.")
END(L, "Walls, made of software.", "One box,", "many networks")
L = reel(3, "4 bytes that keep networks apart", "The 802.1Q tag.", "These 4 bytes keep whole networks apart")
L.scene("a", "The label", dict(type="stage", acc="amber", items=[rw("to | from | content", 3.7, "0.1", "blue", w=9.0, h=0.62), T("42 bytes", 0, 2.7, "0.1", 0.6, "soft"), rw("to | from | 20 | content", 1.3, "0.2", "amber", w=9.4, h=0.56, hot=["0.2"]), T("46 bytes", 0, 0.3, "0.2", 0.6, "amber", d=14), T("many trains, one track", 0, -1.3, "0.3", 0.68, "white"), T("1 to 4094", 0, -2.5, "1.0", 0.9, "green"), T("only between switches!", 0, -3.8, "1.0", 0.65, "red", d=40)]),
  "|Here's a normal frame, forty two bytes. |Now the switch puts a small label into it. Network number twenty. In my recording, it has forty six bytes. |So one cable can carry many networks, like many trains on one track. At the end, the label's taken off.",
  "|The number goes from one to four thousand and ninety four. And this cable never goes to a person, only between switches.")
END(L, "One cable, many networks.", "4 bytes,", "one number")
L = reel(4, "The partner who opened the door", "Target, 2013.", "How an AC company led to 40M stolen cards")
L.scene("a", "End of 2013", dict(type="stage", acc="red", items=[B("small partner: a login", 0, 3.6, "0.1", (8.6, 1.2, 0.9), "blue", h=0.58), down(0, 2.9, 2.2, "0.2", "red"), B("the big shop chain", 0, 1.5, "0.2", (8.6, 1.2, 0.9), "amber", h=0.58), down(0, 0.8, 0.1, "0.2", "red", d=20), B("the cash desks", 0, -0.6, "0.2", (8.6, 1.2, 0.9), "red", h=0.58, d=26), T("40 million cards", 0, -2.1, "0.3", 0.95, "red"), T("one partner, one room", 0, -3.8, "1.0", 0.72, "green")]),
  "|A small company for air conditioning had a login at the big shop chain Target. Attackers stole it. |From there, they got on, step by step, until they reached the cash desks. |Forty million cards!",
  "|Why could a partner reach the cash desks at all? That's the question. Today, we say, a partner gets one door, and one room. The air conditioning company sees the air conditioning, and nothing else.")
END(L, "Always ask: where was the wall missing?", "One partner,", "one room")
L = reel(5, "A network plan for an office", "Five VLANs for 30 people.", "Steal this network plan for any office")
L.scene("a", "The plan", dict(type="stage", acc="green", items=[B(t, 0, 3.8 - i * 1.6, a, (8.8, 1.4, 0.9), c, h=0.6, subh=0.78, sub=u, d=k) for i, (t, u, a, c, k) in enumerate([("10  office", "print, internet", "0.1", "blue", 0), ("20  servers", "only from the office", "0.1", "green", 50), ("30  guests", "only internet", "0.2", "amber", 0), ("40  things", "no way out", "0.2", "violet", 45), ("99  admins", "the menus of the switches", "1.0", "red", 0)])]),
  "|Ten is the office. It may print, and go to the internet. Twenty are the servers. You only get there from the office. |Thirty are the guests. Only internet. And forty are the things, cameras and lamps. They've got no way out.",
  "|And ninety nine is for the menus of the switches. Only two people may go there. And if a way isn't on the list, the answer is no.")
END(L, "If it's not on the list: no.", "Five numbers,", "a safe office")
L = reel(6, "A VLAN alone is not security", "Rules at the door.", "Your VLANs protect NOTHING without this")
L.scene("a", "The door", dict(type="stage", acc="amber", items=[B("router with rules", 0, 3.7, "0.1", (8.4, 1.2, 0.9), "amber", h=0.62), *[rw(t, 2.1 - i * 1.2, a, c, w=9.2, h=0.56, d=k) for i, (t, a, c, k) in enumerate([("office > printer  yes", "0.2", "green", 0), ("guests > net      yes", "0.2", "green", 26), ("guests > office    no", "0.3", "red", 0), ("camera > net       no", "0.3", "red", 30)])], T("everything else: no", 0, -3.5, "1.0", 0.8, "white")]),
  "|A V LAN is only the wall. But every wall has a door, the router. And there, you need rules. |The office may print. Guests may go to the internet. |But guests may not go to the office, and cameras may not go out.",
  "|And the last rule is the most important one. Everything else, no! Many people build beautiful walls, and then the router lets everybody through. So always test it yourself.")
END(L, "Walls and rules, together.", "No rules?", "no protection")
