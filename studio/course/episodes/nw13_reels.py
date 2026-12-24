"""Reels for Networking 13, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 13, "ip address", c="nw")
L = reel(1, "ping 3232235787: who answers?", "An IP address is one number.", "I pinged 3232235787, and it ANSWERED")
L.scene("a", "One number", dict(type="stage", acc="blue", items=[rw("ping 3232235787", 3.7, "0", "blue", w=8.8, h=0.72), rw("from 192.168.1.11", 2.3, "0.1", "green", w=8.8, h=0.66, hot=["0.1"]), T("192 x 16,777,216", 0, 0.8, "0.2", 0.62, "amber"), T("+ 168 x 65,536", 0, 0.0, "0.2", 0.62, "amber", d=10), T("+ 1 x 256 + 11", 0, -0.8, "0.2", 0.62, "amber", d=20), T("a link with only a number?", 0, -2.8, "1.0", 0.62, "white"), T("do not click", 0, -3.8, "1.0", 0.9, "red", d=14)]),
  "|The answer comes from one nine two, dot one six eight, dot one, dot eleven. It's the same address! |For a computer, an I P address is only one big number. We've made four small ones out of it, because we can remember them better.",
  "|And sometimes, somebody uses that for a trick. They send you a link with only a number, so you can't see where it leads. So don't click on it.")
END(L, "Four numbers, or one: the same address.", "One number,", "two faces")
L = reel(2, "The farm that got blamed for the internet", "600 million IP addresses, one house.", "600 MILLION IP addresses at ONE farm")
L.scene("a", "Kansas", dict(type="stage", acc="amber", items=[M("person", 0, 2.7, "0", 1.0, "amber"), T("police at the door, for years", 0, 0.6, "0.1", 0.6, "red"), T("somewhere in the USA", 0, -0.7, "0.2", 0.62, "blue"), T("= the middle of the map", 0, -1.5, "0.2", 0.62, "blue", d=14), T("= this farm", 0, -2.3, "0.2", 0.75, "amber", d=28), T("a hint, not a proof", 0, -4.0, "1.0", 0.8, "green")]),
  "|The police came, and angry people, for years. And the family didn't know why. |A company had a list, where every I P address is. If it only knew, somewhere in the U S A, it took a point near the middle. The farm! Six hundred million addresses pointed to it.",
  "|After a court case, the point was moved into a lake. So an I P address is only a hint.")
END(L, "Never ring at a door because of an IP.", "An IP is a hint", "not a home")
L = reel(3, "169.254: your laptop calls for help", "Special IP addresses.", "Seeing 169.254? Your laptop needs HELP")
L.scene("a", "Three special ones", dict(type="stage", acc="red", items=[*[B(t, 0, 3.6 - i * 1.7, a, (8.8, 1.5, 0.9), c, h=0.72, mono=True, subh=0.78, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("169.254.x.x", "nobody gave me an address", "0.1", "red"), ("127.0.0.1", "myself", "0.2", "green"), ("0.0.0.0", "all my addresses", "0.3", "amber")])], T("check: cable, then router", 0, -2.6, "1.0", 0.7, "white")]),
  "|One six nine, dot two five four means, I've asked for an address, but nobody has answered! |One two seven, dot zero, dot zero, dot one, that's always myself. |And four zeros mean, on all my addresses. In a server, that's an open door for the whole network.",
  "|So if you see the first one, don't search in your browser. Look at the cable, then at the wifi, and then at the router. One of them is sleeping.")
END(L, "Read the address, and you know the fault.", "169.254 =", "no address")
L = reel(4, "The street and the house", "How an IP address is read.", "Every IP address hides TWO things")
L.scene("a", "Two parts", dict(type="stage", acc="green", items=[B("192.168.1", 0, 3.4, "0.1", (8.4, 1.6, 0.9), "blue", h=0.95, mono=True, subh=0.7, sub="the street = the network"), B(".11", 0, 1.4, "0.2", (8.4, 1.6, 0.9), "amber", h=0.95, mono=True, subh=0.7, sub="the house = the device"), T("same street?", 0, -0.4, "0.3", 0.75, "white"), T("yes: straight to it", 0, -1.4, "0.3", 0.62, "green", d=16), T("no: over the router", 0, -2.3, "0.3", 0.62, "red", d=30), T("/24 = where the border is", 0, -4.0, "1.0", 0.65, "blue")]),
  "|The first part is the network, like a street. |The second part is the device, like the number of a house. |Before every packet, your computer asks only one question. Is that my street? Then directly. If not, over the router.",
  "|And how does it know where the street ends? From the small number behind it, slash twenty four. It means, the first twenty four bits are the street.")
END(L, "One question before every packet.", "Street,", "then house")
L = reel(5, "Somebody is attacking your server: do this", "whois, block, report.", "Someone attacks your server? Do THIS")
L.scene("a", "Your own server", dict(type="stage", acc="green", items=[rw("Failed password", 3.8, "0.1", "red", w=8.8, h=0.65), rw("from 203.0.113.9", 2.6, "0.1", "red", w=8.8, h=0.65, d=12), rw("whois 203.0.113.9", 0.9, "0.2", "blue", w=8.8, h=0.65, hot=["0.2"]), rw("abuse@example.net", -0.3, "0.2", "green", w=8.8, h=0.65, d=30), T("block, then report", 0, -2.0, "0.3", 0.8, "white"), T("never hack back", 0, -3.8, "1.0", 0.8, "red")]),
  "|Your log is full of this line. Failed password, from this address, again and again. |Type whois, and the address. You'll see, which provider it belongs to. And there's a line with abuse. |So block the address, and write to them, with the time, and the lines of the log.",
  "|And never attack back! Mostly, it's the infected computer of somebody who doesn't know anything about it.")
END(L, "Calm, and with notes.", "Block, report,", "stay calm")
L = reel(6, "The world has run out of IP addresses", "4.3 billion, all given out.", "The internet RAN OUT of addresses. So how...?")
L.scene("a", "4.3 billion", dict(type="stage", acc="amber", items=[T("4,294,967,296", 0, 3.8, "0.1", 0.95, "white", mono=True), rw("1970s   an experiment", 2.3, "0.1", "blue", w=8.8, h=0.56, d=16), rw("2011    the last blocks", 1.1, "0.2", "amber", w=8.8, h=0.56), rw("2019    Europe: empty", -0.1, "0.2", "red", w=8.8, h=0.56, d=34), T("1  many share one", 0, -1.8, "0.3", 0.68, "green"), T("2  IPv6", 0, -2.8, "0.3", 0.68, "green", d=20), T("sold like land", 0, -4.1, "1.0", 0.65, "soft")]),
  "|A bit less than four point three billion. In the seventies, that was enough, because it was only an experiment. |In twenty eleven, the last big blocks were given out, and in twenty nineteen, Europe had none left. |It still works, because many devices share one address, and because there's a new version.",
  "|And until everybody has the new one, old addresses are bought and sold, like land.")
END(L, "An experiment that never ended.", "4.3 billion", "were not enough")
