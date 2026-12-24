"""Reels for Networking 04, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 4, "osi model", c="nw")
L = reel(1, "One packet, four envelopes", "14 + 20 + 32 + 71 = 137 bytes.", "I opened a real internet packet")
L.scene("a", "137 bytes, opened", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.65, a, (8.6 - i * 0.9, 1.5, 0.9), c, h=0.62, subh=0.75, sub=u, hot=[a], d=k) for i, (t, u, a, c, k) in enumerate([("Ethernet: 14", "the next device", "0.1", "steel", 0), ("IP: 20", "which computer", "0.1", "blue", 20), ("TCP: 32", "which program", "0.2", "amber", 0), ("HTTP: 71", "the question itself", "0.2", "green", 24)])], T("= 137 bytes", 0, -3.5, "1.0", 0.95, "white")]),
  "|The first envelope says, which device next to me should take it. The second one, which computer in the world. |The third, for which program. And inside, there's the letter. Get me the page, please.",
  "|Fourteen, plus twenty, plus thirty two, plus seventy one. Every packet of the internet is built like this, an envelope in an envelope.")
END(L, "Now you've seen the layers.", "4 envelopes,", "one letter")
L = reel(2, "Layer 2, 3, 4, 7: what do they mean?", "The four that people use at work.", "The only OSI layers people actually use")
L.scene("a", "The four you need", dict(type="stage", acc="violet", items=[*[B(t, 0, 3.6 - i * 1.7, a, (8.4, 1.5, 0.9), c, h=0.62, subh=0.75, sub=u, hot=[a], d=k) for i, (t, u, a, c, k) in enumerate([("7  program", "HTTP, DNS, SSH", "0.1", "green", 0), ("4  door", "TCP, UDP, ports", "0.1", "amber", 20), ("3  address", "IP, routers", "0.2", "blue", 0), ("2  next step", "MAC, switches", "0.2", "steel", 22)])], T("1 = the cable itself", 0, -3.5, "1.0", 0.62, "soft")]),
  "|Seven is the program, for example your browser. Four is the door, with a number. |Three is the address in the world, that's where routers work. And two is only the next step, from device to device.",
  "|Layer one is the cable itself. And five and six? In real life, they belong to the program. So if somebody says, that's a layer three problem, you know, it's about addresses.")
END(L, "Two, three, four, seven.", "2, 3, 4, 7", "that's it")
L = reel(3, "Find any network fault in one minute", "From the bottom to the top.", "Website down? Check in THIS order")
L.scene("a", "Bottom to top", dict(type="stage", acc="green", items=[*[rw(t, -2.4 + i * 1.8, a, c, w=8.8, h=0.56, hot=[a], d=k) for i, (t, a, c, k) in enumerate([("ip link", "0.1", "steel", 0), ("ping 10.0.0.2", "0.1", "blue", 26), ("nc -zv 10.0.0.2 443", "0.2", "amber", 0), ("curl -v", "1.0", "green", 0)])], *[T(t, 0, -3.35 + i * 1.8, a, 0.45, "soft", d=k) for i, (t, a, k) in enumerate([("is the cable in?", "0.1", 6), ("does the computer answer?", "0.1", 32), ("is the door open?", "0.2", 6), ("what does the program say?", "1.0", 6)])]]),
  "|First, the cable. Is the connection up? Then, a ping. Does the computer answer? |Then the door. Is somebody listening on four hundred and forty three?",
  "|And only at the end, ask the program itself. Each step cuts away half of the possible reasons. If the ping works, and the door's closed, then the web server has stopped. You don't have to touch the cables any more.")
END(L, "From the bottom to the top.", "Cable, address,", "door, program")
L = reel(4, "Your firewall is blind here", "Layer 4 against layer 7.", "Your firewall can't see THIS attack")
L.scene("a", "The open door", dict(type="stage", acc="red", items=[B("attack in the text", 0, 3.6, "0.1", (8.4, 1.2, 0.9), "red", h=0.6), down(0, 2.9, 2.1, "0.1", "red"), B("firewall", 0, 1.3, "0.1", (8.4, 1.5, 0.9), "amber", h=0.65, subh=0.75, sub="door 443: allowed", d=14), down(0, 0.4, -0.4, "0.2", "red"), B("web shop", 0, -1.1, "0.2", (8.4, 1.2, 0.9), "blue", h=0.6), T("it never read the letter", 0, -2.5, "0.2", 0.62, "red", d=16), T("on which layer?", 0, -3.9, "1.0", 0.8, "green")]),
  "|A simple firewall looks at the outside. From where, to where, which door? Door four hundred and forty three is the website, so it's allowed. |And the attack in the text goes straight through. The firewall has never read the letter.",
  "|So you also need somebody who reads what's said. And most of all, a shop that's programmed carefully.")
END(L, "Ask: on which layer does it look?", "A firewall?", "which layer?")
L = reel(5, "Why your apps work on wifi and on 5G", "Only the lowest layer changes.", "Why apps don't care if it's wifi or 5G")
L.scene("a", "One part is changed", dict(type="stage", acc="blue", items=[B("browser", 0, 3.7, "0.1", (8.2, 1.15, 0.9), "green", h=0.62), B("TCP", 0, 2.35, "0.1", (8.2, 1.15, 0.9), "amber", h=0.62, d=10), B("IP", 0, 1.0, "0.1", (8.2, 1.15, 0.9), "blue", h=0.62, d=20), *[B(t, -2.85 + i * 2.85, -0.8, "0.2", (2.6, 1.2, 0.9), "violet", h=0.55, d=i * 10) for i, t in enumerate(["cable", "wifi", "5G"])], T("only this one changes", 0, -2.2, "0.2", 0.6, "violet", d=30), T("small parts, clear jobs", 0, -3.7, "1.0", 0.7, "green")]),
  "|The browser is the same, and the rules in the middle are the same. |Only the lowest layer is different. Cable, wifi, or five G. The others don't even notice it.",
  "|That's the secret of layers. Each one has one job, and doesn't care how the others do theirs. When wifi was invented, nobody had to write a new browser. Only one small part was new.")
END(L, "Change one layer, keep the others.", "One layer,", "one job")
L = reel(6, "The perfect plan that lost", "OSI against TCP/IP.", "The PERFECT internet plan that failed")
L.scene("a", "Two plans", dict(type="stage", acc="violet", items=[T("OSI", -2.4, 3.6, "0.1", 1.2, "violet"), T("7 layers", -2.4, 2.4, "0.1", 0.6, "soft"), T("a committee", -2.4, 1.6, "0.1", 0.55, "soft"), T("TCP/IP", 2.4, 3.6, "0.2", 1.1, "green"), T("4 layers", 2.4, 2.4, "0.2", 0.6, "soft"), T("already running", 2.4, 1.6, "0.2", 0.55, "green"), T("free for everybody", 2.4, 0.9, "0.2", 0.5, "soft", d=12), T("the words have stayed", 0, -1.2, "0.3", 0.7, "amber"), T("layer 3, layer 7 ...", 0, -2.4, "0.3", 0.6, "white", d=12), T("running beats perfect", 0, -3.8, "1.0", 0.72, "green")]),
  "|One was made by a big international committee. O S I, seven layers, beautiful on paper. |The other one was simple, with four layers. But it was already running, and everybody could have it for free. |The simple one has won. From the big plan, only the words have stayed.",
  "|So remember that for your own projects. A small thing that works beats a perfect plan.")
END(L, "Running beats perfect.", "Build it,", "then improve it")
