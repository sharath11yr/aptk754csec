"""Reels for Networking 05, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 5, "how the internet works", c="nw")
L = reel(1, "99% of the internet lies under the sea", "Glass, light and ships.", "The internet is NOT in the sky")
L.scene("a", "On the ground of the sea", dict(type="stage", acc="blue", items=[T("99%", 0, 3.4, "0.1", 1.9, "blue"), T("between the continents", 0, 1.9, "0.1", 0.6, "soft"), W([[-4.2, 0.9, 0], [0, 0.2, 0.1], [4.2, 0.9, 0]], "0.1", "green", r=0.13), T("a fiber, thinner than a hair", 0, -0.7, "0.2", 0.6, "white"), T("150 to 200 faults a year", 0, -2.1, "0.3", 0.65, "red"), T("a ship repairs it", 0, -3.5, "1.0", 0.75, "green")]),
  "|About ninety nine percent of the data between the continents goes through cables, on the ground of the sea. |Inside, there's glass, thinner than a hair, and a laser sends flashes of light. |Every year, one hundred and fifty to two hundred faults happen. Not by sharks! Mostly by anchors, and fishing nets.",
  "|Then a ship lifts the cable up, and joins the glass again.")
END(L, "Your message swims, it doesn't fly.", "Light, glass,", "and the sea")
L = reel(2, "2.4 or 5 GHz: which wifi should you choose?", "Range against speed.", "You're using the WRONG wifi")
L.scene("a", "Two kinds", dict(type="stage", acc="violet", items=[B("2.4 GHz", 0, 3.5, "0.1", (7.6, 1.3, 0.9), "amber", h=0.85), T("far, through walls", 0, 2.3, "0.1", 0.6, "green"), T("slow, full of neighbours", 0, 1.5, "0.1", 0.6, "red", d=12), B("5 GHz", 0, -0.2, "0.2", (7.6, 1.3, 0.9), "blue", h=0.85), T("fast, more room", 0, -1.4, "0.2", 0.6, "green"), T("walls stop it", 0, -2.2, "0.2", 0.6, "red", d=12), T("same room: 5     far away: 2.4", 0, -3.8, "1.0", 0.55, "white")]),
  "|Two point four goes far, and through walls. But it's slow, and all your neighbours are there, too. Even the microwave oven disturbs it. |Five gigahertz is much faster, and there's more room. But every wall costs it a lot.",
  "|So it's easy. In the same room as the router, take five. Two rooms away, take two point four.")
END(L, "Near: five. Far: two point four.", "Near: 5", "far: 2.4")
L = reel(3, "Why are network cables twisted?", "Noise on both wires disappears.", "Why are the wires inside twisted?")
L.scene("a", "Two wires, one trick", dict(type="stage", acc="amber", items=[*[W([[-4.0 + k * 1.0, 3.2 + (0.4 if (k + j) % 2 else -0.4), 0], [-3.5 + k * 1.0, 3.2, 0.2 if j else -0.2], [-3.0 + k * 1.0, 3.2 + (-0.4 if (k + j) % 2 else 0.4), 0]], "0", "amber" if j else "blue", d=k * 3, r=0.09) for k in range(8) for j in range(2)], T("signal: opposite on both", 0, 1.6, "0.1", 0.6, "white"), T("noise: the same on both", 0, 0.4, "0.2", 0.6, "red"), T("subtract", 0, -1.0, "0.3", 0.9, "amber"), T("the noise is gone", 0, -2.2, "0.3", 0.8, "green", d=14), T("100 meters at most", 0, -3.8, "1.0", 0.65, "soft")]),
  "|The signal goes through both wires, but opposite. One goes up, the other goes down. |Now a motor next to it disturbs the cable. Because they're twisted, it hits both in the same way. |The computer takes the difference. The signal stays, and the noise is gone!",
  "|But it gets weaker with every meter. After one hundred meters, you need a switch, or glass.")
END(L, "A twist against the noise.", "Twisted", "against noise")
L = reel(4, "Only one device can talk on your wifi", "Wifi is like one microphone.", "On wifi, only ONE device can talk")
L.scene("a", "One microphone", dict(type="stage", acc="red", items=[*[M("phone", -3.2 + i * 2.13, 3.0, "0", 0.5, d=i * 5) for i in range(4)], *[T(t, -3.2 + i * 2.13, 1.4, "0.1", 0.5, c, d=i * 8) for i, (t, c) in enumerate([("talks", "green"), ("waits", "red"), ("waits", "red"), ("waits", "red")])], T("then the next one", 0, 0.1, "0.2", 0.65, "amber"), T("full bars, and still slow", 0, -1.2, "0.3", 0.65, "white"), B("cable = your own line", 0, -3.2, "1.0", (8.4, 1.3, 0.9), "green", h=0.62, hot=["1.0"])]),
  "|One phone sends, and all the others on this channel have to wait. Your neighbours, too! |It happens so fast that you don't see it. |But in the evening, with twenty devices, everything gets slow. And your phone still shows full bars, because they only say how loud you hear the router.",
  "|So give a cable to everything that never moves. The T V, the computer. Then the air is free.")
END(L, "What never moves gets a cable.", "Never moves?", "take a cable")
L = reel(5, "The open socket in the waiting room", "Network sockets and 802.1X.", "This wall socket can open a whole company")
L.scene("a", "Behind the plant", dict(type="stage", acc="red", items=[B("socket in the wall", 0, 3.5, "0.1", (8.2, 1.5, 0.9), "red", h=0.62, subh=0.75, sub="waiting room", hot=["0.1"]), down(0, 2.6, 1.7, "0.2", "red"), B("office network", 0, 0.9, "0.2", (8.2, 1.2, 0.9), "blue", h=0.62), T("no password needed", 0, -0.5, "0.2", 0.65, "amber", d=14), rw("off, if nobody needs it", -2.0, "1.0", "green", w=8.8, h=0.56), rw("802.1X: who are you?", -3.3, "1.0", "green", w=8.8, h=0.56, d=24)]),
  "|The wifi has a strong password. But behind the plant, there's an open network socket. |Whoever puts a cable in, is in the office network. No password, nothing!",
  "|The defence is easy. Turn off every socket that nobody uses. And a good switch asks first, who are you, before it opens the line. If you test a company, always with permission, look at the walls, too.")
END(L, "Look at the walls, too.", "Not only", "the wifi")
L = reel(6, "What does a 1 look like in the real world?", "Voltage, light, radio wave.", "What does a 0 or 1 actually look like?")
L.scene("a", "Three bodies for one bit", dict(type="stage", acc="green", items=[*[B(t, 0, 3.4 - i * 1.9, a, (8.2, 1.6, 0.9), c, h=0.75, subh=0.8, sub=u, hot=[a], d=k) for i, (t, u, a, c, k) in enumerate([("copper", "voltage up, down", "0.1", "amber", 0), ("glass", "light on, off", "0.2", "blue", 0), ("air", "a wave, changed a little", "0.3", "violet", 0)])], T("a flashlight works, too", 0, -3.0, "1.0", 0.7, "green")]),
  "|In a copper cable, it's electricity. A bit higher, a bit lower. |In glass, it's light. On, and off. |And in the air, it's a radio wave that's changed a little, thousands of times in every moment.",
  "|The trick's always the same. Two sides agree, this means zero, and this means one. You could do it with a flashlight, from window to window. Your cable does it a billion times in a second.")
END(L, "Zero and one are only an agreement.", "0 and 1:", "an agreement")
