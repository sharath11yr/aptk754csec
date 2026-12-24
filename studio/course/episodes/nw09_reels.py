"""Reels for Networking 09, written separately for the vertical screen. Defensive only."""
from scenekit import *
reel = reels(__file__, 9, "arp spoofing", c="nw")
L = reel(1, "One false answer: 3 of 3 packets at the wrong computer", "ARP spoofing in a closed lab.", "One false message fooled this computer")
L.scene("a", "My closed lab", dict(type="stage", acc="red", items=[rw(".12  is at  ...:12", 3.7, "0.1", "green", w=8.8, h=0.62), T("the table is right", 0, 2.7, "0.1", 0.55, "soft"), rw("computer 13:  I am .12", 1.4, "0.2", "red", w=9.0, h=0.58, hot=["0.2"]), rw(".12  is at  ...:13", 0.0, "0.2", "red", w=8.8, h=0.62, d=30), T("3 of 3 packets", 0, -1.6, "0.3", 1.0, "red"), T("at the wrong computer", 0, -2.6, "0.3", 0.62, "soft", d=10), T("only in your own lab!", 0, -3.9, "1.0", 0.62, "green")]),
  "|Computer eleven knows, number twelve has this MAC address. Correct. |Now computer thirteen sends one single answer, that nobody has asked for. Number twelve, that's me! And the table changes. |I sent three packets to number twelve, and all three arrived at thirteen.",
  "|In a foreign network, that's a crime. In your own lab, it shows you why we need protection.")
END(L, "One frame was enough.", "ARP believes", "everybody")
L = reel(2, "Check if someone is in the middle", "Two IP addresses, one MAC.", "Is someone spying on your wifi? Check this")
L.scene("a", "Look at the table", dict(type="stage", acc="amber", items=[rw("arp -a", 3.8, "0.1", "blue", w=6.0, h=0.7), rw(".1    ...:2e   router", 2.0, "0.2", "red", w=9.0, h=0.56, hot=["0.2"]), rw(".23   ...:2e   ???", 0.7, "0.2", "red", w=9.0, h=0.56, d=12), T("two devices, one MAC", 0, -0.7, "0.2", 0.7, "red", d=24), T("suspicious", 0, -1.8, "0.2", 0.8, "amber", d=34), T("write down your router's MAC", 0, -3.6, "1.0", 0.58, "green")]),
  "|Open a terminal, and type A R P, minus A. You see all the devices that your computer knows. |Now look at the MAC addresses. If your router and another device have the same one, that's suspicious. Somebody could've said, I'm the router!",
  "|And a trick for today. Write down the MAC address of your router, while everything's fine. Then you can compare it later.")
END(L, "Everybody needs their own MAC.", "Same MAC twice?", "ask why")
L = reel(3, "Three small rules stopped the attack", "ARP inspection in the switch.", "3 tiny rules stopped this network attack")
L.scene("a", "The guard", dict(type="stage", acc="green", items=[*[rw(t, 3.8 - i * 1.15, "0.1", "blue", w=7.6, h=0.62, d=i * 8) for i, t in enumerate(["port 1 = .11", "port 2 = .12", "port 3 = .13"])], rw("port 3:  I am .12", 0.0, "0.2", "red", w=8.6, h=0.62, hot=["0.2"]), T("not on the list", 0, -1.2, "0.2", 0.7, "amber", d=14), T("1 packet dropped", 0, -2.4, "0.3", 0.9, "green"), T("dynamic ARP inspection", 0, -3.9, "1.0", 0.62, "white")]),
  "|The switch has a list. Who lives behind which socket? |Now socket three says, I'm number twelve. But that's not on the list! |So the switch throws it away. In my lab, one packet was dropped, and the table of the victim stayed correct.",
  "|On big switches, it's called dynamic A R P inspection. It's been there for many years. Somebody only has to turn it on.")
END(L, "The switch knows who lives where.", "The computers trust,", "the switch checks")
L = reel(4, "Clean server, infected website", "An ARP case from 2009.", "Clean server, but the website had a virus")
L.scene("a", "2009", dict(type="stage", acc="red", items=[*[M("rack", -3.3 + i * 2.2, 3.0, "0.1", 0.42, d=i * 5) for i in range(4)], T("files: clean", 0, 1.4, "0.1", 0.65, "green"), T("pages: infected", 0, 0.5, "0.1", 0.65, "red", d=14), T("one ill server said:", 0, -0.9, "0.2", 0.58, "soft"), rw("I am the router", -1.9, "0.2", "red", w=7.4, h=0.68, hot=["0.2"]), T("https, also inside", 0, -3.7, "1.0", 0.8, "green")]),
  "|The owners looked at their files, again and again, and everything was clean. But the visitors got bad code! |One single server in the same network was infected. It had told all the others, I'm the router. So the pages went through it, and it put something in.",
  "|The lesson is, if the file's clean, and the page isn't, look at the way between them. And use H T T P S, also inside.")
END(L, "Look at the way, not only at the file.", "Clean file?", "check the way")
L = reel(5, "Never click this warning away", "Certificate warnings in public wifi.", "NEVER ignore this browser warning")
L.scene("a", "In a foreign wifi", dict(type="stage", acc="amber", items=[M("lock", 0, 3.0, "0", 1.7, "red"), T("not private", 0, 1.1, "0.1", 0.85, "red"), T("somebody plays the website", 0, 0.0, "0.1", 0.58, "white", d=14), T("but has no certificate", 0, -0.9, "0.2", 0.58, "amber"), T("close the page", 0, -2.4, "0.3", 0.9, "green"), T("use mobile data", 0, -3.8, "1.0", 0.7, "green")]),
  "|Somebody between you and the website could be playing the website. |But they don't have the right certificate, the identity card. So your browser says, stop! |If you click continue, you give your password to a stranger. So close the page.",
  "|Sometimes, it's only a login page of the wifi, or a website with an old certificate. But you can't know that. So use your mobile data, and try it again.")
END(L, "The warning is your friend.", "Warning?", "close the page")
L = reel(6, "How to work safely in a cafe", "https, warnings, VPN, mobile data.", "Working from a cafe? Do these 4 things")
L.scene("a", "Four rules", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.7, a, (8.8, 1.5, 0.9), c, h=0.6, subh=0.75, sub=u, hot=[a], d=k) for i, (t, u, a, c, k) in enumerate([("1  https", "the middle sees only noise", "0.1", "green", 0), ("2  no warnings", "never click them away", "0.2", "red", 0), ("3  company VPN", "a closed tube", "0.3", "blue", 0), ("4  your phone", "for the really important", "1.0", "amber", 0)])]]),
  "|One, look for H T T P S. Then somebody in the middle sees only noise. |Two, never click a certificate warning away. |Three, for company work, use the V P N of your company. Everything goes through a closed tube.",
  "|And four, for your bank, use the mobile data of your phone. All guests have the same wifi password. So they're inside, just like you.")
END(L, "Then the middle is boring.", "Four rules,", "one coffee")
