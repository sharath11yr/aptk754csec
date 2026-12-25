"""Acted Linux reel (new style, sample): what happens when we type ls. Inside the computer first, then where it is really used."""
from scenekit import *
from lesson import Lesson
L = Lesson(__file__, "lx90_r1", "What happens when you type ls?", dict(title="What REALLY happens when you type ls in Linux? #shorts", description="Follow two small letters through a Linux computer: the shell, the program ls, the kernel, the disk, and back. And see where it is used every day: on web servers and inside Android phones.\n\n#shorts #linux #cybersecurity", tags=["linux", "ls command", "linux kernel", "learn linux", "cyber security"]), portrait=True, speed=0.98)
L.ep["acted"] = 1
P = lambda **k: dict(k="person", s=1.42, **k)
ASHA = dict(shirt="#f0b13c", pants="#3b4f73", hair="#2a1712", longhair=True)
LS = dict(shirt="#45b581", pants="#2f4a52", cap="#2f9c6b", skin="#e0ae88", hair="#5b3a22")
KERNEL = dict(shirt="#3d6fd1", pants="#26344f", cap="#274f9e", skin="#a8704c", hair="#1c120d")
RAVI = dict(shirt="#d9e2ec", pants="#34455c", hair="#1c120d", skin="#b57a54")
SHELF = dict(k="shelf", pos=[0, 0, -4.4], w=9.4, rows=4)
COUNTER = dict(k="counter", pos=[2.4, 0, -1.4], w=5.4)
L.scene("hook", "What happens when you type ls?", dict(type="act", env="room", floor=-5.0, items=[
    dict(k="table", pos=[0, 0, 0], w=8.6), dict(k="term", pos=[0, 2.1, 0], s=0.98, fs=130, lines=[dict(t="ls", p="$", type=True, at="0.1", d=-6)]),
    dict(k="badge", t="ls", mono=True, c="#3fcf93", tc="#0c2a1e", pos=[0, 5.0, 0.6], s=1.4, at="0.2", to=[dict(at="0.2", d=8, pos=[0, 7.4, 2.0], len=24)])],
    cam=[["0", 0, 1.8, 25, 0, 0.8, 0], ["0.2", 0, 0.9, 18, 0, 0.6, 0]]),
  "What happens inside the computer, |when you type l s in Linux? |Let's go in, and follow it.")
L.scene("ask", "Inside the computer", dict(type="act", env="store", floor=-5.0, items=[
    SHELF, COUNTER, P(pos=[2.7, 0, -2.6], face=-0.6, **KERNEL, do=[dict(at="0.2", p="stop", until="1.0"), dict(at="1.0", d=16, p="give", until="1.0", ud=44), dict(at="1.0", d=50, p="think")], hold=[dict(k="paper", t="?", at="1.0", d=34, s=0.62, grip=[0, 0.3, 0.15])]),
    dict(k="badge", t="kernel", c="#3d6fd1", tc="#ffffff", pos=[2.7, 6.9, -2.2], s=0.85, at="0.2"), dict(k="badge", t="ls", mono=True, c="#3fcf93", tc="#0c2a1e", pos=[-1.3, 6.9, 0.6], s=0.85, at="0.1", d=26),
    P(pos=[-6.6, 0, 0.8], face=1.57, **LS, to=[dict(at="0", pos=[-1.3, 0, 0.6], len=56, face=1.2)], do=[dict(at="0.2", d=6, p="think", until="1.0"), dict(at="1.0", p="give", until="1.0", ud=40)], hold=[dict(k="paper", t="?", at="0", until="1.0", ud=34, s=0.62, rot=[0, 0, 0], grip=[0, 0.3, 0.15])])],
    cam=[["0", -0.8, 1.2, 25, -0.4, -0.4, 0], ["0.2", 0.5, 1.2, 21, 0.4, 0, 0]]),
  "The shell starts a small program. |Its name is ls. |But it may not touch the disk. Only the kernel may do that!",
  "|So ls asks: what's in this folder?")
L.scene("fetch", "Only the kernel reads the disk", dict(type="act", env="store", floor=-5.0, items=[
    dict(SHELF, pick="0.1", pd=10), COUNTER, dict(k="tick", pos=[2.7, 7.4, -2.0], s=0.75, at="0", d=8, until="0.1"),
    P(pos=[2.7, 0, -2.6], face=-0.6, **KERNEL, to=[dict(at="0.1", d=-10, pos=[0.4, 0, -3.0], len=26, face=3.14), dict(at="0.2", d=-14, pos=[2.2, 0, -2.6], len=26, face=-0.75)], do=[dict(at="0", p="think", len=1, until="0.1"), dict(at="0.1", d=16, p="up", until="0.2", ud=-14), dict(at="0.2", d=10, p="give", until="0.2", ud=40)], hold=[dict(k="paper", at="0.2", d=-12, until="0.2", ud=24, s=0.75, grip=[0, 0.35, 0.2])]),
    P(pos=[-1.3, 0, 0.6], face=1.2, **LS, do=[dict(at="0.2", d=12, p="give", until="0.2", ud=44), dict(at="0.2", d=48, p="show")], turnto=[dict(at="0.2", d=46, face=0.15)], hold=[dict(k="paper", at="0.2", d=22, s=0.85, grip=[0, 0.5, 0.15])])],
    cam=[["0", 0.6, 1.2, 21, 0.5, 0.2, 0], ["0.2", -0.2, 1.2, 22, 0, 0, 0]]),
  "The kernel checks: is this allowed? Yes. |It reads the names from the disk, |and hands back a list.")
L.scene("back", "And here's the answer", dict(type="act", env="room", floor=-5.0, items=[
    dict(k="table", pos=[0, 0, 0], w=8.6), dict(k="term", pos=[0, 2.1, 0], s=0.98, fs=110, lines=[dict(t="ls", p="$", at="0"), dict(t="photos  notes", at="0", d=6, color="#6fc3ff"), dict(t="music", at="0", d=6, color="#6fc3ff")])] + [dict(k="folder", icon=i, pos=[x, 5.2, 0.5], at="0", d=14 + j * 7, s=1.05, float=j + 1, to=[dict(at="0", d=14 + j * 7, pos=[x, 8.1, 1.2], len=20)]) for j, (x, i) in enumerate([(-2.6, 1), (0, 2), (2.6, 3)])],
    cam=[["0", 0, 1.8, 22, 0, 1.0, 0]]),
  "And your screen shows it. All of that takes less time than a blink.")
L.scene("server", "Used on real web servers", dict(type="act", env="dc", floor=-5.0, items=[
    *[dict(k="rack", pos=[x, 4.4, z], s=1.25, n=13, rot=[0, r, 0]) for x, z, r in [(-4.6, -3.2, 0.5), (4.6, -3.2, -0.5), (-1.95, -5.6, 0), (1.95, -5.6, 0)]],
    P(pos=[-7.0, 0, 0.0], **RAVI, to=[dict(at="0", pos=[-2.55, 0, 0.3], len=44, face=1.0)], do=[dict(at="0.1", d=-8, p="type", until="0.2"), dict(at="0.2", d=6, p="shock")]),
    dict(k="table", pos=[1.35, 0, 0.2], w=6.0), dict(k="term", pos=[1.55, 2.08, 0.2], s=0.72, fs=104, rot=[0, -0.12, 0], at="0", lines=[dict(t="ls /var/log", p="$", type=True, at="0.1"), dict(t="auth.log  nginx", at="0.2", color="#e8eef6"), dict(t="syslog", at="0.2", color="#e8eef6")])],
    cam=[["0", 0, 1.8, 25, 0, 0.6, 0], ["0.1", 0.3, 1.0, 19.5, 0.2, -0.3, 0]]),
  "And where is it really used? Most websites run on Linux servers. |An engineer types ls, |to find the log file with the strange logins.")
L.scene("phone", "And inside your phone", dict(type="act", env="net", floor=-5.0, items=[
    dict(k="phone", pos=[-1.6, 5.0, 0], s=1.7, rot=[0, 0.25, 0]), dict(k="badge", t="Linux kernel", c="#3d6fd1", tc="#ffffff", pos=[0.4, 10.2, 0.5], s=0.8, at="0.1"),
    P(pos=[7.0, 0, 1.2], **KERNEL, to=[dict(at="0.1", d=-6, pos=[2.6, 0, 1.2], len=34, face=-0.3)], do=[dict(at="0.1", d=26, p="wave", until="0.2"), dict(at="0.2", d=8, p="show")], hold=[dict(k="folder", icon=1, at="0.2", s=0.8, grip=[0, 0.45, 0.2])])],
    cam=[["0", 0, 1.6, 23, 0, 0.4, 0]]),
  "Your Android phone has a Linux kernel, too. |When you open your files, |it's the same question, and the same helper.")
L.scene("end", "", dict(type="act", env="store", floor=-5.0, items=[SHELF, P(pos=[-1.7, 0, 0.8], face=0.2, **LS, do=[dict(at="0", d=6, p="wave", until="0.1"), dict(at="0.1", d=6, p="show")], hold=[dict(k="paper", at="0.1", s=0.8, grip=[0, 0.45, 0.15])]), P(pos=[1.8, 0, 0.8], face=-0.2, **KERNEL, do=[dict(at="0.1", p="happy")]),
    dict(k="badge", t="ls = what's in here?", c="#ffffff", pos=[0, 8.6, 1.0], s=0.85, at="0.1")], cam=[["0", 0, 1.2, 23, 0, 0.2, 0]]),
  "Two small letters, one question: |what's in here?")
L.save()
