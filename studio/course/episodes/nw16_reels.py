"""Reels for Networking 16, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 16, "dhcp", c="nw")
L = reel(1, "DORA: how your phone gets its address", "Four messages.", "Who gave your phone its IP address?")
L.scene("a", "D O R A", dict(type="stage", acc="green", items=[*[B(t, 0, 3.5 - i * 1.7, f"0.{i + 1}" if i < 3 else "1.0", (8.8, 1.5, 0.9), c, h=0.66, subh=0.78, sub=u, hot=[f"0.{i + 1}" if i < 3 else "1.0"]) for i, (t, u, c) in enumerate([("Discover", "is there anybody?", "amber"), ("Offer", "take .113", "green"), ("Request", "yes, I would like .113", "amber"), ("Ack", "it is yours, for one hour", "green")])]]),
  "|Discover. Your phone shouts, is there anybody who gives out addresses? |Offer. Somebody answers, take one hundred and thirteen. |Request. Yes, please, I'd like that one.",
  "|And acknowledge. Okay, it's yours, for one hour. Look at the first letters. D, O, R, A. Dora! Every network exam in the world asks this question. And now, you'll never forget it.")
END(L, "Four messages, and you're in.", "D O R A", "like the name")
L = reel(2, "3 of 5 devices believed the wrong server", "Rogue DHCP in a closed lab.", "3 of 5 devices trusted the WRONG server")
L.scene("a", "My closed lab", dict(type="stage", acc="red", items=[*[rw(t, 3.7 - i * 1.02, "0.1", c, w=8.8, h=0.56, d=i * 12) for i, (t, c) in enumerate([("1   router .1", "green"), ("2   router .13  !", "red"), ("3   router .13  !", "red"), ("4   router .13  !", "red"), ("5   router .1", "green")])], T("the first offer wins", 0, -1.7, "0.2", 0.7, "amber"), T("with a guard: 0 of 5", 0, -3.1, "1.0", 0.85, "green"), T("DHCP snooping", 0, -4.1, "1.0", 0.6, "white", d=20)]),
  "|Five new devices came into my network. Two of them got the right router, and three of them the false one! |The devices simply take the first offer. Nobody asks for a proof. And whoever's your router sees where all your data goes.",
  "|Then I set one rule in the switch. Only the real server may answer. The same test again, and it was zero of five! That's called D H C P snooping.")
END(L, "The fastest is not always the right one.", "One rule:", "3 becomes 0")
L = reel(3, "The wifi is full, but the room is empty", "Lease time.", "WiFi FULL, but the room is EMPTY?")
L.scene("a", "A cafe at 11 o'clock", dict(type="stage", acc="amber", items=[T("100 addresses", 0, 3.9, "0.1", 0.75, "white"), T("rented for 24 hours", 0, 3.0, "0.1", 0.62, "red", d=16), *[rw(t, 1.6 - i * 1.15, "0.2", c, w=8.8, h=0.58, d=i * 16) for i, (t, c) in enumerate([(" 8:00   80 free", "green"), ("10:00   30 free", "amber"), ("11:00    0 free", "red")])], T("they left, and kept them", 0, -2.1, "0.3", 0.62, "white"), T("1 hour, not 24", 0, -3.7, "1.0", 0.95, "green")]),
  "|The router has a hundred addresses, and every guest rents one for twenty four hours. |At eight, there are eighty free. At ten, thirty. At eleven, zero! |Most of the guests are long gone, but they've taken their address with them.",
  "|So make the time shorter. One hour is enough for a cafe. In an office, eight hours are good. It costs nothing, and you only change one number.")
END(L, "An address is rented, not owned.", "Many guests:", "short lease")
L = reel(4, "Always the same address for the printer", "DHCP reservation.", "Printer lost AGAIN? Fix it forever")
L.scene("a", "One line in the router", dict(type="stage", acc="blue", items=[B("printer", 0, 3.5, "0", (5.6, 1.2, 0.9), "blue", h=0.66), T("yesterday .23, today .41", 0, 2.2, "0.1", 0.62, "red"), rw("02:a4:..:7f", 0.8, "0.2", "amber", w=8.0, h=0.72), T("always", 0, -0.3, "0.2", 0.6, "soft", d=8), rw("192.168.1.50", -1.4, "0.2", "green", w=8.0, h=0.72, d=16), T("reserve it in the router", 0, -3.2, "1.0", 0.66, "white"), T("do not type it in", 0, -4.1, "1.0", 0.6, "red", d=24)]),
  "|The printer got a new address, and your computer still looks for the old one. |So make a reservation in the router. This MAC address always gets number fifty. Finished!",
  "|You could also type the address into the printer by hand. But then nobody knows about it, and one day, a second device gets the same one. With a reservation, everything's in one single list, and you can find it again after three years.")
END(L, "One list, and nobody gets lost.", "Reserve it,", "don't type it")
L = reel(5, "Who was 192.168.1.113 yesterday?", "The lease list as evidence.", "Which device did it? This list KNOWS")
L.scene("a", "The list of the server", dict(type="stage", acc="violet", items=[T("alarm: .113 at 19:30", 0, 3.8, "0.1", 0.72, "red"), *[rw(t, 2.3 - i * 1.15, "0.2", c, w=9.0, h=0.54, d=i * 10, **({"hot": ["0.3"]} if i == 1 else {})) for i, (t, c) in enumerate([(".112  ..:2b  18-20h", "blue"), (".113  ..:14  19-20h", "green"), (".114  ..:9c  19-21h", "blue")])], T("device ..:14", 0, -1.6, "0.3", 0.9, "green"), T("then: the switch table, port 4", 0, -2.7, "0.3", 0.56, "white", d=30), T("keep the list for weeks", 0, -4.1, "1.0", 0.66, "amber")]),
  "|There was an alarm, and all you have is an address, and a time. But addresses change! |So look into the list of the D H C P server. It wrote down, who had which address, and when. |At half past seven, it was the device that ends with fourteen. And the table of the switch shows you the socket.",
  "|So keep this list for some weeks. On the day when you need it, it's gold.")
END(L, "Address and time, then you know the device.", "No list,", "no answer")
L = reel(6, "The router from home", "A second DHCP server in the office.", "One old router took the office OFFLINE")
L.scene("a", "The detective work", dict(type="stage", acc="red", items=[B("old router from home", 0, 3.6, "0.1", (8.6, 1.2, 0.9), "red", h=0.6), T("gives out addresses, too", 0, 2.4, "0.1", 0.6, "red", d=16), *[B(t, 0, 0.9 - i * 1.6, "0.2" if i < 2 else "0.3", (8.8, 1.4, 0.9), c, h=0.58, subh=0.8, sub=u, d=(i % 2) * 34) for i, (t, u, c) in enumerate([("1  who is my router?", "192.168.0.1 ? not ours", "amber"), ("2  arp -a", "its MAC address", "blue"), ("3  the switch table", "socket 17", "green")])], T("be friendly", 0, -4.1, "1.0", 0.75, "white")]),
  "|Somebody needed more sockets, and plugged in their old router. But this one gives out addresses, too! |So look at your router address. That's not ours! Then A R P shows you its MAC address. |And the table in the switch tells you, it's behind socket seventeen.",
  "|There's a small box under a desk, and a very surprised colleague. They only wanted to help. So be friendly, and turn on the protection.")
END(L, "Three tables, one culprit.", "Strange router?", "find the box")
