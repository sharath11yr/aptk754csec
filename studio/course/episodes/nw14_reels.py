"""Reels for Networking 14, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 14, "subnet", c="nw")
L = reel(1, "Subnetting is only a cake", "Halves of 256.", "Subnetting is just CUTTING A CAKE")
def cut(n, y, at, c, t, d=0): return [B(t, -4.4 + 8.8 / n * (i + 0.5), y, at, (8.8 / n - 0.16, 1.05, 0.9), c, h=min(0.62, 1.9 / n + 0.12), mono=True, d=d + i * 5) for i in range(n)]
L.scene("a", "256 pieces", dict(type="stage", acc="amber", items=[*cut(1, 3.7, "0.1", "blue", "/24  256"), *cut(2, 2.4, "0.2", "green", "/25 128"), *cut(4, 1.1, "0.3", "amber", "64"), T("/26", 0, 0.1, "0.3", 0.6, "amber", mono=True, d=20), T("256 128 64 32 16 8 4", 0, -1.8, "1.0", 0.66, "white", mono=True), T("one more = half", 0, -3.4, "1.0", 0.8, "green", d=24)]),
  "|A cake with two hundred and fifty six pieces. That's slash twenty four. |One cut through the middle, two halves with a hundred and twenty eight. Slash twenty five. |Cut them again, four parts with sixty four. Slash twenty six!",
  "|So every step makes it half as big. You only have to remember this row. One twenty eight, sixty four, thirty two, sixteen, eight, four. Say it aloud two times, and it stays.")
END(L, "One step more, half the size.", "/24 = 256", "then halve it")
L = reel(2, "192.168.1.77/26: solve it in 4 steps", "An exam question without a calculator.", "Solve ANY subnet question in 4 steps")
L.scene("a", "192.168.1.77/26", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.7, a, (8.8, 1.5, 0.9), c, h=0.66, subh=0.8, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("1  size: 64", "/26", "0.1", "amber"), ("2  start: 64", "0, 64, 128, 192", "0.2", "green"), ("3  end: 127", "the next one is 128", "0.3", "green"), ("4  devices: 62", "64 - 2", "1.0", "blue")])]]),
  "|Step one, the size. Slash twenty six is sixty four. |Step two, count in steps of sixty four. Zero, sixty four, a hundred and twenty eight. Seventy seven is between them, so it starts at sixty four. |Step three, the next one begins at one twenty eight, so this one ends at one twenty seven.",
  "|And step four, take two away. The first is the name of the network, the last one is the shout to everybody. Sixty two devices. Done!")
END(L, "Size, start, end, minus two.", "4 steps,", "no calculator")
L = reel(3, "Same cable, but unreachable", "A wrong subnet mask.", "Same cable, but they CAN'T talk. Why?")
L.scene("a", "My two lab computers", dict(type="stage", acc="red", items=[*[M("mon", x, 3.3, "0", 0.8) for x in (-2.7, 2.7)], T(".11/26", -2.7, 1.9, "0", 0.55, "blue", mono=True), T(".77/26", 2.7, 1.9, "0", 0.55, "amber", mono=True), T("unreachable", 0, 0.7, "0.1", 0.95, "red"), T("0 to 63", -2.7, -0.7, "0.2", 0.62, "blue"), T("64 to 127", 2.7, -0.7, "0.2", 0.62, "amber"), T("two streets, no router", 0, -1.8, "0.3", 0.65, "white"), T("strange fault? the mask!", 0, -3.6, "1.0", 0.68, "green")]),
  "|I send a ping, and I get, network is unreachable. |The reason is slash twenty six. The first street goes from zero to sixty three. The second one starts at sixty four. |So for them, that's two different streets, and there's no router between them!",
  "|With slash twenty four, it worked at once. So if a device can reach some computers, but not the others, look at the mask first, and then at the cable.")
END(L, "One small number, a whole day of searching.", "Look at", "the mask")
L = reel(4, "One missing digit opened the firewall", "/28 or /2.", "ONE missing digit let in a BILLION")
L.scene("a", "A firewall rule", dict(type="stage", acc="red", items=[rw("203.0.113.16/28", 3.6, "0.1", "green", w=8.8, h=0.75), T("16 addresses: our office", 0, 2.4, "0.1", 0.6, "green", d=12), rw("203.0.113.16/2", 0.9, "0.2", "red", w=8.8, h=0.75, hot=["0.2"]), T("1 billion addresses", 0, -0.4, "0.2", 0.85, "red", d=20), T("/32 = exactly one", 0, -2.3, "1.0", 0.68, "white"), T("/0 = the whole world", 0, -3.3, "1.0", 0.68, "amber", d=30)]),
  "|Only our office may reach the server. So slash twenty eight, sixteen addresses. Perfect! |But somebody forgets the eight. Slash two. Now a quarter of the whole internet may come in. And nobody notices it, because the office still works.",
  "|So remember two numbers. Slash thirty two is exactly one address. And slash zero is the whole world. If you see it in a rule, stop, and ask why.")
END(L, "Read the small number twice.", "/32: one", "/0: everybody")
L = reel(5, "Your VPN fails at home? Look here", "Two networks with the same addresses.", "VPN won't work at home? This is why")
L.scene("a", "Two times the same street", dict(type="stage", acc="amber", items=[B("home", 0, 3.5, "0.1", (8.4, 1.5, 0.9), "blue", h=0.62, subh=0.8, sub="192.168.1.0/24"), B("office", 0, 1.7, "0.1", (8.4, 1.5, 0.9), "violet", h=0.62, subh=0.8, sub="192.168.1.0/24", d=16), T("where is .50?", 0, 0.1, "0.2", 0.8, "red"), T("both have one", 0, -0.8, "0.2", 0.6, "soft", d=14), T("home: take 192.168.77.0", 0, -2.5, "0.3", 0.62, "green"), T("companies: plan it", 0, -3.9, "1.0", 0.68, "white")]),
  "|Your home and your office use the same street. |So where's the server number fifty? Your computer looks for it at home, and doesn't find it! |The solution. Change your home network in the router, for example to dot seventy seven.",
  "|And companies have the same problem, when one buys the other. Then somebody has to give new addresses to hundreds of computers. So don't take dot one. Everybody has that one!")
END(L, "Don't take the street that everybody has.", "Same street?", "change yours")
L = reel(6, "Too small in the cloud", "/28 has 11 addresses, not 16.", "This cloud network was TOO SMALL")
L.scene("a", "10.0.1.0/28", dict(type="stage", acc="violet", items=[T("16", 0, 3.5, "0.1", 1.5, "white"), T("- 5 for the cloud", 0, 2.0, "0.2", 0.7, "amber"), T("= 11", 0, 0.5, "0.2", 1.4, "red", d=20), T("server 12: no address", 0, -1.1, "0.3", 0.7, "red"), rw("/24  =  251 free", -2.8, "1.0", "green", w=8.4, h=0.72), T("inside, they are free", 0, -4.0, "1.0", 0.6, "soft", d=14)]),
  "|Slash twenty eight, that's sixteen addresses. |But at Amazon, for example, five in every subnet belong to the cloud. So only eleven are left. |Then comes the biggest shopping day of the year. The system wants to start more servers, and number twelve gets no address!",
  "|And you can't simply make it bigger later. So take a slash twenty four from the beginning. Inside, addresses don't cost anything.")
END(L, "Count, then take more.", "Think big", "from the start")
