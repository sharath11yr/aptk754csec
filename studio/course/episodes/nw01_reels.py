"""Reels for Networking 01, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 1, "internet", c="nw")
L = reel(1, "The first message on the internet was only 2 letters", "29 October 1969: LO.", "The internet crashed on its FIRST message")
L.scene("a", "29 October 1969", dict(type="stage", acc="violet", items=[T("Los Angeles", -2.4, 3.9, "0", 0.55, "soft"), T("Stanford", 2.4, 3.9, "0", 0.55, "soft"), go(-3.6, 3.6, 3.1, "0.1", "amber"), T("L", -2.4, 1.3, "0.1", 2.6, "green"), T("O", 0, 1.3, "0.1", 2.6, "green", d=24), T("G", 2.4, 1.3, "0.2", 2.6, "red"), T("crash", 0, -0.6, "0.2", 1.0, "red", d=12), T("one hour later: LOGIN", 0, -2.4, "1.0", 0.7, "green"), T("ARPANET", 0, -3.6, "1.0", 0.7, "soft", d=12)]),
  "A student in Los Angeles wants to type the word login, on a computer in Stanford. |L. It arrives. O. It arrives. |G. And the other computer crashes!",
  "|So the first message in history was, L O. An hour later, it was repaired, and the whole word went through. This network was called ARPA net, and the internet grew out of it.")
END(L, "Every big thing starts small.", "It began", "with LO")
L = reel(2, "Wifi is not the internet", "Wifi ends at your router.", "Full wifi, but no internet. Why?")
L.scene("a", "Two different things", dict(type="stage", acc="blue", items=[M("phone", 0, 3.3, "0", 0.72), down(0, 1.6, 0.7, "0.1", "blue"), T("wifi", 1.7, 1.2, "0.1", 0.7, "blue"), B("router", 0, -0.1, "0.1", (6.4, 1.3, 0.9), "amber", h=0.8), W([[0, -0.8, 0], [0.02, -1.3, 0.1], [0, -1.8, 0]], "0.2", "green"), T("cable", 1.7, -1.3, "0.2", 0.7, "green"), B("the internet", 0, -2.6, "0.2", (8.2, 1.3, 0.9), "green", h=0.7, hot=["0.2"]), T("test: does printing work?", 0, -4.0, "1.0", 0.6, "amber")]),
  "|Wifi is only the last few meters, from your phone to the router. |The internet begins behind it. If the cable outside is broken, your phone still shows full wifi.",
  "|Here's a quick test. Try to print, or to open the page of your router. If that works, your wifi is fine, and the fault is outside.")
END(L, "Wifi ends at the router.", "Wifi", "is not internet")
L = reel(3, "Why a faster plan doesn't fix your lag", "Bandwidth is lanes, latency is the length of the road.", "You paid for faster internet. Still lagging?")
L.scene("a", "Lanes and length", dict(type="stage", acc="amber", items=[T("bandwidth", 0, 4.0, "0.1", 0.85, "blue"), *[W([[-4.0, 3.0 - i * 0.5, 0], [0, 3.04 - i * 0.5, 0.1], [4.0, 3.0 - i * 0.5, 0]], "0.1", "blue", d=i * 5) for i in range(4)], T("how many lanes", 0, 0.7, "0.1", 0.6, "soft", d=20), T("latency", 0, -0.6, "0.2", 0.85, "amber"), go(-4.0, 4.0, -1.5, "0.2", "amber"), T("how long is the road", 0, -2.4, "0.2", 0.6, "soft"), T("choose a nearer server", 0, -3.8, "1.0", 0.68, "green")]),
  "|Bandwidth is the number of lanes. More lanes, and a film loads faster. |Latency is the length of the road. And even light in glass needs sixty five milliseconds for thirteen thousand kilometers. One way!",
  "|Your game sends only tiny messages. It doesn't need more lanes, it needs a shorter road. So choose a server that's near you.")
END(L, "More lanes, same road.", "Lag?", "shorter road")
L = reel(4, "Hacked through the cooling company", "Target 2013: 40 million cards.", "Hackers used the AIR CONDITIONING company")
L.scene("a", "Target, 2013", dict(type="stage", acc="red", items=[B("cooling company", 0, 3.6, "0.1", (8.0, 1.2, 0.8), "blue", h=0.62), down(0, 2.9, 2.1, "0.1", "red"), B("shop network", 0, 1.4, "0.1", (8.0, 1.2, 0.8), "steel", h=0.62, d=12), down(0, 0.7, -0.1, "0.2", "red"), B("cash desks", 0, -0.8, "0.2", (8.0, 1.2, 0.8), "red", h=0.62, hot=["0.2"]), T("40 million cards", 0, -2.2, "0.2", 0.9, "red", d=14), T("build walls inside", 0, -3.7, "1.0", 0.75, "green")]),
  "|They stole the access of a small company that took care of the cooling, and with it, they came into the network of the shop. |From there, the way to the cash desks was open. Forty million bank cards!",
  "|One wall inside the network would've made it much harder. The cooling needs a connection, but never to the cards.")
END(L, "Not everything may talk to everything.", "Walls inside,", "not only outside")
L = reel(5, "One cable, one country, 38 days offline", "Tonga, January 2022.", "A whole country lost the internet for 38 days")
L.scene("a", "Tonga, 2022", dict(type="stage", acc="blue", items=[B("Tonga", 0, 3.5, "0.1", (6.4, 1.3, 0.9), "green", h=0.85), down(0, 2.8, 1.0, "0.1", "blue"), T("cut", 1.6, 1.9, "0.2", 1.0, "red"), B("Fiji, and the world", 0, 0.3, "0.1", (8.2, 1.3, 0.9), "blue", h=0.65), T("38 days", 0, -1.6, "0.3", 1.5, "amber"), T("a second way", 0, -3.4, "1.0", 0.85, "green")]),
  "|The internet between the continents runs in cables, on the ground of the sea. Tonga had only one. |In January twenty twenty two, a volcano destroyed it. |For thirty eight days, most people there were offline, until a ship had repaired it.",
  "|So every good network has a second way. And ask yourself, do you have one?")
END(L, "One way is no way.", "Always plan", "a second way")
L = reel(6, "What every network needs", "A way, an address, a language, a message.", "Every network needs these 4 things")
L.scene("a", "Like a letter", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.75, a, (8.2, 1.55, 0.9), c, h=0.62, subh=0.75, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("a way", "cable, light, radio", "0.1", "blue"), ("an address", "where to?", "0.1", "amber"), ("a language", "the protocol", "0.2", "violet"), ("a message", "the letter itself", "0.2", "green")])], T("one missing? nothing works", 0, -3.6, "1.0", 0.62, "amber")]),
  "|It needs a street, and an address. Otherwise, nobody knows where to go. |It needs a language that both understand, and of course, the letter itself.",
  "|In networks, the language is called a protocol. That's simply a list of rules. H T T P is one for websites. If only one of these four things is missing, nothing works. So with every fault, check them, one after the other.")
END(L, "Way, address, language, message.", "4 things,", "every network")
