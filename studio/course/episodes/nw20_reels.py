"""Reels for Networking 20, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 20, "ipv6", c="nw")
L = reel(1, "Two rules make IPv6 short", "Writing an IPv6 address.", "IPv6 looks scary? Only 2 RULES")
L.scene("a", "Make it short", dict(type="stage", acc="amber", items=[T("2001:0db8:0000:0000:", 0, 4.0, "0.1", 0.64, "soft", mono=True), T("0000:0000:0000:0001", 0, 3.2, "0.1", 0.64, "soft", mono=True, d=6), T("1  front zeros go away", 0, 2.0, "0.2", 0.66, "amber"), rw("2001:db8:0:0:0:0:0:1", 0.9, "0.2", "amber", w=9.0, h=0.62, d=20), T("2  one chain becomes ::", 0, -0.5, "0.3", 0.66, "green"), rw("2001:db8::1", -1.7, "0.3", "green", w=8.0, h=0.85, d=20, hot=["0.3"]), T(":: only ONCE", 0, -3.8, "1.0", 0.85, "red")]),
  "|This is one address, eight groups with four signs each. |Rule one. The zeros at the front of each group go away. Four zeros become one. |Rule two. One chain of zeros becomes two colons. Finished!",
  "|But only once in every address. If there were two gaps, nobody would know how many zeros belong into which one. And in the browser, put it into square brackets.")
END(L, "Two rules, and the fear is gone.", "Front zeros go,", "one chain is ::")
L = reel(2, "Your phone already uses IPv6", "50% on 28 March 2026.", "HALF the internet has changed. Did you notice?")
L.scene("a", "28 March 2026", dict(type="stage", acc="green", items=[T("50 %", 0, 3.3, "0.1", 2.0, "green"), T("of Google's visitors, one day", 0, 1.8, "0.1", 0.58, "soft", d=12), T("India: about 7 of 10", 0, 0.3, "0.2", 0.8, "amber"), T("old: 4.3 billion", 0, -1.2, "0.3", 0.68, "red"), T("new: 39 digits", 0, -2.2, "0.3", 0.8, "blue", d=20), T("look: ip -6 addr", 0, -4.0, "1.0", 0.72, "white")]),
  "|In March twenty twenty six, for the first time, half of all visitors came to Google with version six. |In India, it's about seven of ten, mostly on their phones. |Because the old addresses are gone. The new ones are a number with thirty nine digits.",
  "|Look at your own device. If there's an address with letters and colons, that doesn't start with F E eighty, then you're one of them. It took about eighteen years, and nearly nobody has noticed it.")
END(L, "It's not the future any more.", "Half the world", "is there")
L = reel(3, "The firewall that forgot IPv6", "Open on the second way.", "Your firewall is ON. The server is OPEN")
L.scene("a", "One server, two ways", dict(type="stage", acc="red", items=[B("IPv4: blocked", 0, 3.4, "0.1", (8.6, 1.5, 0.9), "green", h=0.75), B("IPv6: OPEN", 0, 1.6, "0.2", (8.6, 1.5, 0.9), "red", h=0.85, hot=["0.2"]), rw("ss -tln", -0.2, "0.3", "blue", w=7.0, h=0.68), rw("[::]:3306  LISTEN", -1.4, "0.3", "red", w=8.8, h=0.66, d=20, hot=["0.3"]), T("rules for both, test both", 0, -3.6, "1.0", 0.66, "green")]),
  "|Somebody closes the database in the firewall, and tests it. Blocked! Wonderful. |But the rule was only for version four. The server has a second address, version six, and there, the same door is open. |Type S S. Two colons in square brackets means, I'm listening on every version six address.",
  "|So write your rules for both. And test from outside with both addresses. One test is only half a test.")
END(L, "A good door, and next to it an open window.", "Two ways,", "two locks")
L = reel(4, "Your phone invents its own address", "SLAAC and privacy addresses.", "Your phone INVENTS its own IP address")
L.scene("a", "Without a DHCP server", dict(type="stage", acc="violet", items=[M("phone", 0, 3.4, "0", 0.6), T("is there a router?", 0, 1.7, "0.1", 0.62, "blue"), rw("street: 2001:db8:12:34", 0.5, "0.2", "amber", w=9.0, h=0.58), T("+", 0, -0.4, "0.3", 0.7, "white"), rw("house: random", -1.3, "0.3", "green", w=9.0, h=0.66, hot=["0.3"]), T("tomorrow: a new house", 0, -3.0, "1.0", 0.72, "white"), T("so nobody can follow you", 0, -4.0, "1.0", 0.6, "soft", d=30)]),
  "|Your phone asks, is there a router here? |The router says, yes, and this is the name of the street. That's the first half. |The second half, the house number, is invented by your phone. It asks if it's free, and it's done!",
  "|And the next day, it takes a new one. In the beginning, the MAC address was in the second half, and it never changed. So websites could've followed you everywhere.")
END(L, "The router names the street, you pick the house.", "Random,", "on purpose")
L = reel(5, "The Windows hole that needed no click", "CVE-2024-38063, IPv6.", "No click needed: the IPv6 hole in Windows")
L.scene("a", "August 2024", dict(type="stage", acc="red", items=[T("9.8 of 10", 0, 3.4, "0.1", 1.4, "red"), rw("special IPv6 packets", 1.8, "0.2", "amber", w=8.8, h=0.62), T("no click, no mail", 0, 0.6, "0.2", 0.72, "white", d=24), T("\"we don't use IPv6\"", 0, -0.8, "0.3", 0.7, "soft"), T("it is ON by default", 0, -1.9, "0.3", 0.78, "red", d=24), T("install the update", 0, -3.7, "1.0", 0.85, "green")]),
  "|Microsoft repaired it in August twenty twenty four, and gave it nine point eight of ten. |An attacker only had to send special version six packets to a Windows computer. |Many companies said, we don't use version six. But it's turned on in every Windows, from the first day!",
  "|You don't have to turn it off, even Microsoft doesn't recommend that. Install the update, write rules for it, and look at it, like at the old one.")
END(L, "What's running needs your eyes.", "Unknown is not", "unused")
L = reel(6, "No more subnet maths with IPv6", "Always /64, and fe80.", "IPv6 KILLED subnet maths. Look")
L.scene("a", "Half street, half house", dict(type="stage", acc="blue", items=[B("2001:db8:12:34", 0, 3.4, "0.1", (8.8, 1.5, 0.9), "blue", h=0.72, mono=True, sub="64 bits: the street", subh=0.72), B("::5e1f", 0, 1.6, "0.2", (8.8, 1.5, 0.9), "amber", h=0.72, mono=True, sub="64 bits: the house", subh=0.72), T("always /64", 0, 0.0, "0.3", 1.0, "green"), rw("fe80::  same street", -1.8, "1.0", "violet", w=8.8, h=0.6), rw("::1     myself", -3.0, "1.1", "green", w=8.8, h=0.6)]),
  "|The first half is the street, sixty four bits. |The second half is the house, sixty four bits, too. |A normal network is always slash sixty four. No cake, no mask, no calculating.",
  "|And if an address starts with F E eighty, it's only for your own street. Every device gives itself one. |And two colons, one, that's always yourself, like one two seven, zero, zero, one. So the long addresses are easier to read than the short ones!")
END(L, "Left the street, right the house.", "Always", "slash 64")
