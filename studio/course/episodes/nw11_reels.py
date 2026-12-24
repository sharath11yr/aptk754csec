"""Reels for Networking 11, written separately for the vertical screen. Defensive only."""
from scenekit import *
reel = reels(__file__, 11, "wifi security", c="nw")
L = reel(1, "Your wifi password never flies through the air", "How WPA2 makes a key.", "Your WiFi password is NEVER sent. Really")
L.scene("a", "Both calculate", dict(type="stage", acc="green", items=[B("password + wifi name", 0, 3.6, "0.1", (8.6, 1.2, 0.9), "blue", h=0.6), down(0, 2.8, 2.0, "0.1", "green", d=10), B("mix 4096 times", 0, 1.3, "0.1", (8.6, 1.2, 0.9), "amber", h=0.6, d=16), rw("sunshine1   01e3c877", -0.5, "0.2", "green", w=9.0, h=0.58, hot=["0.2"]), rw("sunshine2   0618c4e6", -1.7, "0.2", "red", w=9.0, h=0.58, d=26), T("both sides: the same key", 0, -3.4, "1.0", 0.68, "white"), T("nobody has sent it", 0, -4.3, "1.0", 0.62, "green", d=14)]),
  "|Your phone takes the password, and the name of the wifi, and mixes them four thousand and ninety six times. |Out comes a key. If you change only one sign, it's a totally different one.",
  "|The router does the same calculation at home. So both have the same key, and nobody has sent it! They only check it, with four short messages. After that, all your data is encrypted.")
END(L, "Both calculate, nobody sends.", "Same input,", "same key")
L = reel(2, "8 digits: gone in 42 seconds", "How long a wifi password lasts.", "Your WiFi password lasts 42 SECONDS?")
L.scene("a", "At 2.4 million guesses a second", dict(type="stage", acc="red", items=[*[B(t, 0, 3.4 - i * 1.95, a, (8.8, 1.7, 0.9), c, h=0.7, subh=0.78, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("42 seconds", "8 digits, like a birthday", "0.1", "red"), ("24 years", "4 random words", "0.2", "amber"), ("188,000 years", "5 random words", "0.3", "green")])], T("long beats complicated", 0, -3.3, "1.0", 0.75, "white")]),
  "|One modern graphics card makes about two point four million guesses a second. Eight digits, like a birthday? Forty two seconds. |Four random words? On average, twenty four years. |And five random words, a hundred and eighty eight thousand years!",
  "|So don't take a short one with funny signs. Take five random words, with a line between them. Your grandmother can type that.")
END(L, "Five random words.", "Long beats", "complicated")
L = reel(3, "The evil twin: same name, other box", "False free wifi.", "This free WiFi put a man in prison")
L.scene("a", "Two boxes, one name", dict(type="stage", acc="red", items=[B("Airport Free WiFi", 0, 3.6, "0.1", (8.4, 1.4, 0.9), "green", h=0.6, subh=0.75, sub="from the airport"), B("Airport Free WiFi", 0, 1.8, "0.1", (8.4, 1.4, 0.9), "red", h=0.6, subh=0.75, sub="from a backpack", d=30), T("the louder one wins", 0, 0.3, "0.2", 0.65, "amber"), T("7 years, 4 months", 0, -1.2, "0.3", 0.9, "red"), T("Australia, November 2025", 0, -2.1, "0.3", 0.5, "soft"), T("never your e-mail password!", 0, -3.8, "1.0", 0.62, "green")]),
  "|A name in the wifi list is only text. Everybody can use it! |And your phone simply takes the louder one. |In Australia, a man did this at airports, and on planes. His page asked for the e mail password. He got more than seven years in prison.",
  "|So remember, a real free wifi never needs the password of your e mail. If a page wants it, leave.")
END(L, "A name is not a proof.", "Same name?", "not the same box")
L = reel(4, "Your home router in 6 steps", "Ten minutes, one time.", "6 router settings to change TODAY")
L.scene("a", "Six steps", dict(type="stage", acc="green", items=[B(t, 0, 3.9 - i * 1.32, a, (8.8, 1.1, 0.9), c, h=0.56, d=k) for i, (t, a, c, k) in enumerate([("1  updates: automatic", "0.1", "green", 0), ("2  new menu password", "0.1", "green", 40), ("3  WPA3, or mixed", "0.2", "blue", 0), ("4  five random words", "0.2", "blue", 40), ("5  WPS: off", "1.0", "amber", 0), ("6  guest wifi: on", "1.0", "amber", 45)])]),
  "|One, turn on automatic updates. Two, change the password of the menu. That's not the wifi password! |Three, choose W P A three, or the mixed mode. And four, take five random words as your password.",
  "|Five, turn off W P S, the method with the little number. It's much easier to guess. And six, turn on the guest wifi, for your guests, the T V, and the lamps. Done! That took ten minutes.")
END(L, "Then do it for your parents.", "10 minutes", "for years")
L = reel(5, "WPA2 or WPA3: what is better?", "Three things WPA3 does better.", "WPA2 vs WPA3: which one should you pick?")
L.scene("a", "Three things", dict(type="stage", acc="green", items=[*[B(t, 0, 3.4 - i * 1.95, a, (8.8, 1.7, 0.9), c, h=0.6, subh=0.8, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("no guessing at home", "every try must ask the router", "0.1", "green"), ("the past stays safe", "a new secret every time", "0.2", "blue"), ("no false goodbye", "nobody throws you out", "0.3", "violet")])], T("old devices? mixed mode", 0, -3.3, "1.0", 0.68, "amber")]),
  "|With W P A two, somebody can record a few messages, go home, and guess for weeks. With W P A three, every single guess has to ask the router. |If they learn your password next year, they still can't read what you sent today. |And they can't throw your phone out with a false goodbye.",
  "|So choose W P A three. And if an old device doesn't like it, take the mixed mode.")
END(L, "Three small wonders.", "WPA3 if you can", "mixed if not")
L = reel(6, "One old wifi, 45.7 million cards", "The TJX case.", "One bad WiFi cost 45.7 MILLION cards")
L.scene("a", "A shop chain", dict(type="stage", acc="amber", items=[B("a shop, still with WEP", 0, 3.6, "0.1", (8.6, 1.2, 0.9), "red", h=0.6), down(0, 2.9, 2.1, "0.2", "red"), B("the center of the company", 0, 1.4, "0.2", (8.6, 1.2, 0.9), "amber", h=0.58), T("45.7 million", 0, -0.5, "0.3", 1.1, "red"), T("card numbers", 0, -1.4, "0.3", 0.6, "soft"), T("an old lock,", 0, -3.0, "1.0", 0.65, "white"), T("and no doors inside", 0, -3.8, "1.0", 0.65, "white", d=10)]),
  "|A big American shop chain. In some shops, the wifi still used W E P, a lock that had been broken for years. |Attackers got in there, and then they walked on, to the center of the company. |Forty five point seven million card numbers were stolen, and nobody noticed it for about seventeen months.",
  "|There were two errors. An old lock on the door, and no doors inside the house.")
END(L, "One weak shop was enough.", "New lock,", "and doors inside")
