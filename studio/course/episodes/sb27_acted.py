"""The acted reel of Security Basics 27: what a cookie is, played in the cloakroom of a theatre."""
from scenekit import *
reel = reels(__file__, 27, "browser cookies", c="sb")
L = reel(1, "What is a cookie, really?", "A cookie is like the ticket from a cloakroom. See it happen, and see why logging out helps.", "What is a COOKIE? See it in a theatre")
L.ep["acted"] = 1
P = lambda **k: dict(k="person", **k)
ASHA = dict(shirt="#f0b13c", pants="#3b4f73", hair="#2a1712", longhair=True, s=1.42)
MAN = dict(shirt="#f3f1ea", apron="#2d3f52", bow="#c43d4b", hair="#5b4a42", skin="#e0ae88", s=1.42)
THIEF = dict(shirt="#2a2f3a", pants="#1c212b", hood="#2a2f3a", shoe="#11151b", glove="#14181f", s=1.42)
COUNTER = dict(k="counter", pos=[2.2, 0, -1.4], w=5.6)
RAIL = lambda *miss: dict(k="rail", pos=[0, 0, -4.0], w=10, y=6.6, miss=list(miss))
# 1  the banner that everybody clicks away
L.scene("hook", "What is a cookie?", dict(type="act", env="room", floor=-5.0, items=[
    dict(k="table", pos=[0, 0, 0], w=8.6), dict(k="book", pos=[0, 2.1, 0], s=0.98, rot=[0, 0, 0], ui=[dict(at="0", page="shop")], pagen=1, banner=["0", "0.1"], cur=[dict(at="0", x=0.4, y=0.45), dict(at="0", d=16, x=0.8, y=0.78), dict(at="0.1", d=-8, len=6, x=0.8, y=0.78, click=1)]),
    dict(k="cookie", pos=[0, 9.4, 1.5], s=0.2, at="0.2", to=[dict(at="0.2", pos=[0, 7.9, 3.0], len=22)], spin=0.03)] + [dict(k="cookie", pos=[x, 12, -1.5], at="0.2", d=i * 4, s=0.55, rot=[0.3, i, 0.4], spin=0.05, to=[dict(at="0.2", d=i * 4, pos=[x, 7.6 + (i % 3) * 1.4, -1.5], len=26)]) for i, x in enumerate([-3.2, 3.2, -2.0, 2.2])],
    cam=[["0", 0, 1.6, 24, 0, 0.6, 0], ["0.2", 0, 3.4, 20, 0, 1.6, 0]]),
  "What is a cookie? You press accept, |and it's gone. But what did you just take? |Come with me, to a theatre.")
# 2  coat in, ticket out
L.scene("give", "Coat in, ticket out", dict(type="act", env="cloakroom", floor=-5.0, items=[
    RAIL(4), COUNTER, P(pos=[2.6, 0, -2.6], face=-0.75, **MAN, do=[dict(at="0.1", p="both", until="0.2"), dict(at="0.2", d=6, p="up", until="0.2", ud=46), dict(at="0.3", p="give", until="1.0", ud=20), dict(at="1.3", p="both", until="1.3", ud=34)], to=[], turnto=[dict(at="0.2", face=-3.1), dict(at="0.2", d=44, face=-0.75)], hold=[dict(k="ticket", at="0.3", d=-6, until="0.3", ud=26, s=0.62, rot=[0, 0.6, 0], grip=[0, 0.05, 0.3])]),
    P(pos=[-6.2, 0, 1.0], face=1.57, **ASHA, to=[dict(at="0", pos=[-1.75, 0, 0.6], len=52, face=1.15)], do=[dict(at="0", p="both", until="0.1", ud=16, len=1), dict(at="0.3", d=12, p="give", until="1.0"), dict(at="1.0", d=6, p="show", until="1.3", ud=8), dict(at="1.3", d=22, p="both")], turnto=[dict(at="1.0", face=0.25), dict(at="1.2", face=1.15), dict(at="1.3", d=40, face=0.5)], hold=[dict(k="ticket", at="0.3", d=24, until="1.3", ud=8, s=0.72, rot=[0, 0, 0], grip=[0, 0.42, 0.12])]),
    dict(k="coat", c="#2f8fa3", pos=[-4.9, 5.1, 1.5], s=1.1, rot=[0, 0.4, 0], at="0", len=1, to=[dict(at="0", pos=[-0.45, 5.1, 1.1], len=52), dict(at="0.1", pos=[1.7, 5.2, -1.6], len=22), dict(at="0.2", d=8, pos=[0.62, 6.37, -4.0], len=36, arc=0.7), dict(at="1.3", d=-14, pos=[1.7, 5.2, -1.6], len=22), dict(at="1.3", d=14, pos=[-0.5, 5.1, 1.2], len=22)], turn=[dict(at="0.2", d=8, rot=[0, 0.95, 0]), dict(at="1.3", d=-14, rot=[0, 0.4, 0])])],
    cam=[["0", -0.8, 1.2, 25, -0.3, -0.6, 0], ["0.2", 0.6, 1.4, 21, 0.5, 0.2, 0], ["1.0", -1.6, 0.6, 16.5, -1.5, -0.2, 0], ["1.2", -0.2, 1.2, 22, 0, -0.1, 0]]),
  "You bring your coat. |They take it, |and hang it up. |And you get a small ticket.",
  "|Later, nobody asks for your name. |You just show the ticket, |and your coat comes back.")
# 3  the same thing in the browser
L.scene("web", "Your browser does the same", dict(type="act", env="net", floor=-5.0, items=[
    dict(k="rack", pos=[0, 8.3, -2], s=1.05, n=6), dict(k="cloud", pos=[-3.3, 10.6, -4], s=1.0, float=1), dict(k="cloud", pos=[3.6, 6.6, -4], s=0.8, float=3),
    dict(k="book", pos=[0, 0.4, 0.4], s=1.02, ui=[dict(at="0", page="login"), dict(at="0.1", page="in", d=26)], cur=[dict(at="0", x=0.62, y=0.93), dict(at="0", d=44, x=0.5, y=0.78, click=1), dict(at="0.2", x=0.2, y=0.55, click=1), dict(at="0.2", d=26, x=0.5, y=0.55, click=1), dict(at="0.2", d=52, x=0.82, y=0.55, click=1)]),
    dict(k="key", pos=[0, 4.0, 2], s=1.0, at="0.0", d=44, rot=[0, 0, 1.57], to=[dict(at="0", d=50, pos=[0, 8.2, 0.2], len=26)], until="0.1", ud=-4),
    dict(k="ticket", n="27", c="#e0a25c", pos=[0, 8.2, 0.2], s=1.3, at="0.1", to=[dict(at="0.1", d=10, pos=[2.9, 6.3, 1.4], len=30, arc=0.4)] + [m for i in range(3) for m in (dict(at="0.2", d=12 + i * 26, pos=[1.2, 8.0, 0.4], len=10), dict(at="0.2", d=23 + i * 26, pos=[2.9, 6.3, 1.4], len=9))], spin=0),
    dict(k="tick", pos=[-1.9, 9.3, 0.2], s=1.0, at="0.2", d=22)],
    cam=[["0", 0, 2.4, 25, 0, 1.0, 0], ["0.2", 0.6, 2.6, 22.5, 0.2, 1.2, 0]]),
  "A website does exactly that. You log in once, |and your browser gets a ticket. That's the cookie. |With every click, it shows the ticket. So you stay logged in.")
# 4  the thief
L.scene("thief", "But who has the ticket ...", dict(type="act", env="cloakroom", floor=-5.0, acc="red", items=[
    RAIL(), COUNTER,
    dict(k="coat", c="#2f8fa3", pos=[0.62, 6.37, -3.95], s=1.1, rot=[0, 0.95, 0], at="0", len=1, to=[dict(at="0.2", pos=[1.5, 5.2, -1.7], len=26), dict(at="0.2", d=30, pos=[0.0, 4.9, 1.6], len=18), dict(at="0.3", d=6, pos=[-7.2, 4.9, 2.0], len=34, lin=1)], turn=[dict(at="0.2", rot=[0, 0.3, 0])]),
    P(pos=[2.6, 0, -2.6], face=-0.6, **MAN, do=[dict(at="0.2", p="both", d=8, until="0.2", ud=40), dict(at="0.3", d=16, p="wave")]),
    P(pos=[-2.9, 0, 2.6], face=0.5, **ASHA, do=[dict(at="0", p="show", len=1, until="0.1"), dict(at="0.1", d=22, p="shock")], hold=[dict(k="ticket", at="0", until="0.1", s=0.72, grip=[0, 0.42, 0.12])], to=[dict(at="0.2", d=-6, pos=[-7.6, 0, 3.4], len=20)]),
    P(pos=[-7.4, 0, 0.6], face=1.57, **THIEF, to=[dict(at="0", pos=[-3.9, 0, 0.8], len=40), dict(at="0.1", d=8, pos=[-0.9, 0, 0.5], len=26, face=1.2), dict(at="0.3", pos=[-8.0, 0, 1.4], len=36, lin=1)], do=[dict(at="0", p="sneak", len=1, until="0.2"), dict(at="0.1", d=-8, p="grab", until="0.1", ud=8), dict(at="0.1", d=26, p="show", until="0.2", ud=14), dict(at="0.2", d=30, p="both")], hold=[dict(k="ticket", at="0.1", until="0.2", ud=24, s=0.72, grip=[0, 0.42, 0.12])])],
    cam=[["0", -1.6, 0.8, 20, -1.6, -0.8, 0], ["0.1", -0.8, 1.0, 22, -0.8, -0.4, 0], ["0.3", -1.4, 1.0, 24, -1.2, -0.4, 0]]),
  "But look. |A thief takes your ticket. |Nobody asks for a name, so he gets your coat, |without any password!")
# 5  log out = the ticket is torn
L.scene("press", "Log out", dict(type="act", env="net", floor=-5.0, items=[
    dict(k="rack", pos=[0, 8.3, -2], s=1.05, n=6), dict(k="cloud", pos=[-3.3, 10.6, -4], s=1.0, float=1), dict(k="cloud", pos=[3.6, 6.6, -4], s=0.8, float=3),
    dict(k="book", pos=[0, 0.4, 0.4], s=1.02, ui=[dict(at="0", page="in"), dict(at="0", d=8, page="menu"), dict(at="0.1", page="shop")], cur=[dict(at="0", x=0.4, y=0.9), dict(at="0", d=12, x=0.75, y=0.56, len=14), dict(at="0.1", d=-10, len=6, x=0.75, y=0.56, click=1)]),
    dict(k="ticket", c="#f2b24a", pos=[0, 8.2, 0.8], s=2.3, at="0", len=8, tear="0.1", td=4)],
    cam=[["0", 0, 2.4, 25, 0, 1.0, 0], ["0.1", 0, 3.4, 20, 0, 2.2, 0]]),
  "So press log out. |And the ticket's torn.")
L.scene("out", "The old ticket is worth nothing", dict(type="act", env="cloakroom", floor=-5.0, items=[
    RAIL(4), COUNTER, dict(k="coat", c="#2f8fa3", pos=[0.62, 6.37, -3.95], s=1.1, rot=[0, 0.95, 0], at="0", len=1),
    P(pos=[2.6, 0, -2.6], face=-0.6, **MAN, do=[dict(at="0.1", p="stop"), dict(at="0.1", p="no")]),
    P(pos=[-4.6, 0, 0.6], face=1.57, **THIEF, to=[dict(at="0", pos=[-1.0, 0, 0.5], len=36, face=1.2), dict(at="0.1", d=40, pos=[-7.6, 0, 1.4], len=60)], do=[dict(at="0", d=22, p="show", until="0.1", ud=14), dict(at="0.1", d=16, p="sad")], hold=[dict(k="ticket", at="0", c="#a9abb0", torn=0.45, s=0.72, grip=[0, 0.42, 0.12], until="0.1", ud=26)]),
    dict(k="cross", pos=[-1.0, 7.6, 1.0], s=1.0, at="0.1", until="0.1", ud=60)],
    cam=[["0", -0.6, 1.0, 21, -0.4, -0.2, 0]]),
  "The thief can come back with it, |and he gets nothing.")
# 6  all devices
L.scene("all", "Log out on all devices", dict(type="act", env="room", floor=-5.0, items=[
    dict(k="table", pos=[0, 0, 0], w=8.8), dict(k="tab", pos=[-2.65, 3.25, 0.4], s=0.82, rot=[-0.12, 0.28, 0]), dict(k="phone", pos=[2.75, 3.62, 0.4], s=0.74, rot=[-0.1, -0.3, 0]),
    P(pos=[-7, 0, -2.2], face=0, **ASHA, to=[dict(at="0", pos=[0.1, 0, -2.2], len=40, face=0)], do=[dict(at="0.1", d=20, p="happy")]),
    dict(k="ticket", pos=[-2.6, 5.9, 0.9], s=1.1, at="0", d=14, float=1, tear="0.1", td=6), dict(k="ticket", pos=[2.7, 6.4, 0.9], s=1.0, at="0", d=22, float=2, tear="0.1", td=14)],
    cam=[["0", 0.2, 1.2, 22, 0.2, 0.2, 0]]),
  "And if you've lost your phone, |press log out on all devices. ")
L.scene("end", "", dict(type="act", env="cloakroom", floor=-5.0, items=[RAIL(4), P(pos=[-6.0, 0, 0.8], **ASHA, to=[dict(at="0", pos=[0, 0, 1.2], len=50, face=0)], do=[dict(at="0.1", p="happy")]), dict(k="cookie", pos=[-1.75, 9.6, 1.2], s=0.95, at="0.1", d=4, spin=0), dict(k="label", t="=", pos=[0, 9.6, 1.2], h=1.7, at="0.1", d=8), dict(k="ticket", pos=[1.85, 9.6, 1.2], s=1.25, at="0.1", d=12)], cam=[["0", 0, 1.2, 23, 0, 0.2, 0]]),
  "So now you know. |A cookie is your ticket. Look after it.")
L.save()
