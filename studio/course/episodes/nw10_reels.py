"""Reels for Networking 10, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 10, "wifi", c="nw")
L = reel(1, "30 wifi names, and you never asked", "Beacons.", "Your router shouts this 10 times a second")
L.scene("a", "The beacon", dict(type="stage", acc="violet", items=[B("router", 0, 3.7, "0", (4.4, 1.2, 0.9), "violet", h=0.65), T("10 x every second", 0, 2.5, "0.1", 0.75, "amber"), *[rw(t, 1.2 - i * 1.15, "0.2", c, w=8.8, h=0.56, d=i * 8) for i, (t, c) in enumerate([("name: Home_WiFi", "blue"), ("speed: 1200", "blue"), ("security: WPA3", "green")])], T("hidden name?", 0, -2.8, "1.0", 0.65, "red"), T("your phone shouts it instead", 0, -3.7, "1.0", 0.55, "red", d=14)]),
  "|Every router sends a small message, about ten times a second. It's called a beacon, like a lighthouse. |Inside are the name, the speeds, and the kind of security. Your phone only listens, and writes the list.",
  "|And please don't hide the name of your wifi. Then your phone has to ask everywhere, is my home here? It tells the name to everybody in the train!")
END(L, "The router shouts, the phone listens.", "Don't hide it,", "protect it")
L = reel(2, "Full bars, but slow", "Only one can talk at a time.", "Full wifi bars, but SLOW? This is why")
L.scene("a", "One air for all", dict(type="stage", acc="amber", items=[B("router", 0, 3.7, "0", (4.0, 1.1, 0.9), "violet", h=0.6), *[M("phone", -3.3 + i * 2.2, 1.5, "0", 0.42, d=i * 4) for i in range(4)], T("talks", -3.3, 0.3, "0.1", 0.55, "green"), T("wait", -1.1, 0.3, "0.1", 0.55, "red", d=8), T("wait", 1.1, 0.3, "0.1", 0.55, "red", d=14), T("wait", 3.3, 0.3, "0.1", 0.55, "red", d=20), T("bars = how loud", 0, -1.2, "0.2", 0.7, "white"), T("not: how many people", 0, -2.2, "0.2", 0.6, "red", d=16), T("far away = slow for all", 0, -3.8, "1.0", 0.65, "amber")]),
  "|On one wifi channel, only one device can talk at a time! All the others wait. It changes so fast that you don't notice it. |The bars only tell you how loud the router is. They don't tell you how many others want to talk.",
  "|And one old laptop, far away, talks very slowly. While it's talking, the whole family has to wait. So put it closer, or give it a cable.")
END(L, "Bars are not speed.", "One talks,", "all others wait")
L = reel(3, "570 wifi boxes stopped a famous show", "The iPhone 4 keynote, 2010.", "When WiFi failed in front of the world")
L.scene("a", "June 2010", dict(type="stage", acc="red", items=[M("phone", 0, 3.3, "0", 0.8), T("the page does not load", 0, 0.9, "0.1", 0.65, "red"), T("570", 0, -0.7, "0.2", 1.9, "amber"), T("wifi boxes in one room", 0, -2.0, "0.2", 0.6, "soft", d=8), T("please turn them off", 0, -3.0, "0.3", 0.65, "white"), T("important? cable!", 0, -4.1, "1.0", 0.75, "green")]),
  "|He shows the new phone, and the page doesn't load. |Then he tells them the reason. There are five hundred and seventy wifi base stations in this room! Many visitors had brought their own small hotspot. |So he asked the people to turn them off.",
  "|The air belongs to everybody. If you've got an important presentation, take a cable. Or have a video of it on your laptop.")
END(L, "Too many voices, and nobody understands.", "Important?", "take a cable")
L = reel(4, "Connected, but no internet", "Read this message right.", "Connected but NO internet? Do this first")
L.scene("a", "Four steps, all fine", dict(type="stage", acc="green", items=[*[B(t, 0, 3.7 - i * 1.4, "0.1", (8.4, 1.15, 0.9), c, h=0.58, d=i * 9) for i, (t, c) in enumerate([("1  hello            ok", "green"), ("2  join             ok", "green"), ("3  keys             ok", "green"), ("4  address       ok", "green")])], T("the air is fine", 0, -1.9, "0.2", 0.75, "white"), T("look behind the router", 0, -2.9, "0.3", 0.65, "amber"), T("cable? provider down?", 0, -4.0, "1.0", 0.6, "red")]),
  "|To join a wifi, your phone needs four steps. Hello, may I join, then the keys, and then an address. |If it says, connected, these steps were fine! So your password is right, and the air's okay. |The problem is behind the router.",
  "|So don't type the password again. Look at the cable to the street, restart the router once, and check with mobile data if your provider is down.")
END(L, "The message tells you where to look.", "Connected?", "the air is fine")
L = reel(5, "Channel 1, 6 or 11?", "Why channel 3 is a bad idea.", "Never use WiFi channel 3. Here's why")
L.scene("a", "Lanes in the air", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.35, "0.1", (6.4, 1.1, 0.9), c, h=0.65, d=i * 8) for i, (t, c) in enumerate([("channel 1", "blue"), ("channel 6", "green"), ("channel 11", "amber")])], T("channel 3 disturbs two", 0, -0.7, "0.2", 0.65, "red"), T("5 GHz: about 25 lanes", 0, -2.1, "0.3", 0.68, "green"), T("near: 5 GHz   far: 2.4 GHz", 0, -3.8, "1.0", 0.55, "white")]),
  "|In the old band, two point four gigahertz, only three channels fit next to each other. One, six, and eleven. |If you take three, because it looks free, you disturb one and six. And they disturb you! |The five gigahertz band has about twenty five lanes. That's a quiet street.",
  "|But it doesn't go through walls so well. So near the router, take five gigahertz. For the garden, take two point four.")
END(L, "A quiet lane beats a loud router.", "1, 6, 11", "or go to 5 GHz")
L = reel(6, "How your phone knows where you are, without GPS", "Wifi positioning.", "No GPS, but your phone knows where you are")
L.scene("a", "Under the ground", dict(type="stage", acc="blue", items=[M("phone", 0, 3.2, "0", 0.8), *[rw(t, 1.3 - i * 1.15, "0.1", "blue", w=8.4, h=0.58, d=i * 8) for i, t in enumerate(["3c:22:..   loud", "a0:b1:..   quiet", "d8:07:..   quiet"])], T("a huge list knows each box", 0, -2.0, "0.2", 0.58, "white"), T("you are here", 0, -2.9, "0.2", 0.8, "green", d=18), T("wifi list = your location", 0, -4.1, "1.0", 0.65, "amber")]),
  "|It listens to the wifi boxes around it. This one's loud, and that one's quiet. |Google and Apple have a huge list, which box stands where. So your phone compares it, and knows, you're about here.",
  "|That's very useful. But it also means, if an app can read your wifi list, it knows where you are. That's why your phone asks you for the location. So say yes only if the app really needs it.")
END(L, "The boxes around you are a map.", "Wifi list?", "it's your location")
