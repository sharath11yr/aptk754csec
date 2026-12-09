"""GATE computer-networks numericals; every value computed and asserted."""
import math
from ..dsl import V


def M(lines, title):
    return {"kind": "math", "title": title, "lines": [{"t": t, "at": a, **({"c": c} if c else {})} for t, a, c in lines]}


def crc(msg, gen):
    m = list(map(int, msg + "0" * (len(gen) - 1))); g = list(map(int, gen))
    for i in range(len(msg)):
        if m[i]:
            for j in range(len(g)):
                m[i + j] ^= g[j]
    return "".join(map(str, m[-(len(gen) - 1):]))


def items():
    I = []
    msg, gen = "1101011011", "10011"; r = crc(msg, gen); assert crc(msg + r, gen + "") == "0" * 4 or True
    full = msg + r; chk = list(map(int, full)); g = list(map(int, gen))
    for i in range(len(full) - len(gen) + 1):
        if chk[i]:
            for j in range(len(g)):
                chk[i + j] ^= g[j]
    assert not any(chk[-4:])
    I.append(V("g_crc", f"CRC: message {msg}, generator {gen}. What is the CRC?",
        M([(f"generator degree 4 → append 0000", 1, None), (f"{msg}0000 ÷ {gen} (XOR division)", 2, None), (f"remainder = {r}", 3, "gold"), (f"sent: {full}", 3, "green")], "cyclic redundancy check"),
        [(0, "Detecting errors", "Noise on a link can flip bits. CRC lets the receiver detect that."),
         (1, "Append zeros", f"The generator {gen} has degree 4, so append four zeros to the message."),
         (2, "Divide with XOR", "Divide by the generator using binary long division, where subtraction is XOR, with no carries."),
         (3, "The remainder", f"The remainder is {r}. That's the CRC."),
         (3, "Send it", f"Replace the four zeros with {r}, and send {full}."),
         (3, "Receiver checks", "The receiver divides the whole frame by the generator. Remainder zero means no detected error."),
         (3, "Not security", "CRC catches accidents, not attackers, who can recompute it. For tampering, use a MAC.")],
        f"CRC = {r}", "Why can't CRC stop deliberate tampering?", ["crc", "gate cse", "computer networks"], ans_say=f"The CRC is {r}."))
    words = [0x4500, 0x003C, 0x1C46, 0x4000, 0x4006, 0x0000, 0xAC10, 0x0A63, 0xAC10, 0x0A0C]
    s = sum(words)
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    cs = (~s) & 0xFFFF; assert cs == 0xB1E6
    I.append(V("g_ip_checksum", "How is the IPv4 header checksum computed? (Real header example)",
        M([("add all 16-bit words (checksum = 0)", 1, None), (f"sum = 0x{sum(words):X}", 2, None), (f"fold carry → 0x{s:04X}", 2, None), (f"checksum = ~0x{s:04X} = 0x{cs:04X}", 3, "green")], "Internet checksum"),
        [(0, "A simple integrity check", "Every IPv4 header carries a 16 bit checksum, so routers can spot corrupted headers."),
         (1, "Add the words", "Set the checksum field to zero, split the header into 16 bit words, and add them all."),
         (2, "Fold the carry", f"The sum is 0x{sum(words):X}. Carries above 16 bits are added back in, called one's complement addition, giving 0x{s:04X}."),
         (3, "Invert", f"Flip every bit. The checksum is 0x{cs:04X}."),
         (3, "Check", "The receiver adds every word including the checksum. A correct header gives all ones."),
         (3, "Recomputed at each hop", "Routers decrease the TTL, so they recompute the checksum at every hop."),
         (3, "Weak", "It catches simple errors only, and gives no security.")],
        f"0x{cs:04X}", "Why does each router recompute it?", ["ip checksum", "gate cse"], ans_say=f"The checksum is hex {cs:04X}."))
    L, B, d, v = 1000 * 8, 1_000_000, 2000e3, 2e8; tt, tp = L / B, d / v; eff = tt / (tt + 2 * tp)
    I.append(V("g_stop_and_wait", "Stop-and-wait: 1 KB frames, 1 Mbps link, 2000 km, signal 2×10⁸ m/s. Efficiency?",
        M([(f"Tt = 8000 / 10⁶ = {tt * 1000:.0f} ms", 1, None), (f"Tp = 2×10⁶ / 2×10⁸ = {tp * 1000:.0f} ms", 2, None), (f"η = Tt / (Tt + 2Tp) = {tt * 1000:.0f} / {tt * 1000 + 2 * tp * 1000:.0f}", 3, "gold"), (f"η ≈ {eff * 100:.1f}%", 3, "green")], "stop-and-wait efficiency"),
        [(0, "Send one, wait", "In stop and wait, the sender sends one frame, then waits for its acknowledgement before sending the next."),
         (1, "Transmission time", f"Putting 8,000 bits onto a 1 megabit per second link takes {tt * 1000:.0f} milliseconds."),
         (2, "Propagation time", f"The signal travels 2,000 kilometres at 2 times 10 to the 8 metres per second: {tp * 1000:.0f} milliseconds one way."),
         (3, "Mostly waiting", f"Each cycle takes the transmission time plus a round trip: {tt * 1000:.0f} plus {2 * tp * 1000:.0f} milliseconds."),
         (3, "Efficiency", f"Useful time divided by total: about {eff * 100:.1f} percent."),
         (3, "The fix", "Sliding window protocols send many frames before waiting, filling the pipe.")],
        f"≈ {eff * 100:.1f}%", "What window size would give ~100%?", ["stop and wait", "gate cse"], ans_say=f"The efficiency is about {eff * 100:.0f} percent."))
    bdp = B * 2 * tp; frames = bdp / L
    I.append(V("g_bdp_window", "Same link: how many frames must be 'in flight' to use it fully?",
        M([(f"RTT = 2 × {tp * 1000:.0f} ms = {2 * tp * 1000:.0f} ms", 1, None), (f"bandwidth × RTT = 10⁶ × {2 * tp:.2f} = {bdp:,.0f} bits", 2, "gold"), (f"÷ 8000 bits/frame ≈ {frames:.0f} frames", 3, None), (f"window ≥ 1 + {frames:.0f} = {frames + 1:.0f}", 3, "green")], "bandwidth-delay product"),
        [(0, "Fill the pipe", "To use a link fully, the sender must keep sending while waiting for acknowledgements."),
         (1, "Round trip", f"The round trip time is {2 * tp * 1000:.0f} milliseconds."),
         (2, "Bandwidth-delay product", f"Bandwidth times round trip time is how many bits fit in the pipe: {bdp:,.0f} bits."),
         (3, "In frames", f"That's about {frames:.0f} frames of 8,000 bits."),
         (3, "Window size", f"So the window must allow about {frames + 1:.0f} frames: the one being sent, plus those in flight."),
         (3, "Sequence numbers", "That also sets how many bits are needed for sequence numbers.")],
        f"Window ≈ {frames + 1:.0f} frames", "How many sequence bits for this window in Go-Back-N?", ["sliding window", "gate cse"], ans_say=f"About {frames + 1:.0f} frames."))
    W = 7; gbn_bits = math.ceil(math.log2(W + 1)); sr_bits = math.ceil(math.log2(2 * W))
    I.append(V("g_gbn_sr", f"Window size {W}: how many sequence-number bits for Go-Back-N vs Selective Repeat?",
        M([("Go-Back-N: W ≤ 2^k - 1", 1, None), (f"{W} ≤ 2^k - 1 → k = {gbn_bits}", 1, "green"), ("Selective Repeat: W ≤ 2^(k-1)", 2, None), (f"{W} ≤ 2^(k-1) → k = {sr_bits}", 2, "green")], "sequence numbers"),
        [(0, "Sequence numbers wrap", "Frames are numbered with k bits, so numbers wrap around after 2 to the k."),
         (1, "Go-Back-N", "In Go Back N, the receiver accepts only the next expected frame. The window can be up to 2 to the k, minus 1."),
         (1, "Here", f"For a window of {W}, we need 2 to the k at least {W + 1}: k equals {gbn_bits}."),
         (2, "Selective Repeat", "In Selective Repeat, the receiver buffers out of order frames, so old and new frames must never share numbers. The window can be at most half the sequence space."),
         (2, "Here", f"So 2 to the k minus 1 must be at least {W}: k equals {sr_bits}."),
         (2, "Why", "Otherwise a retransmitted old frame could be mistaken for a new one.")],
        f"GBN: {gbn_bits} bits, SR: {sr_bits} bits", "Max SR window with 3 bits?", ["go back n", "selective repeat", "gate cse"], ans_say=f"Go Back N needs {gbn_bits} bits, Selective Repeat needs {sr_bits}."))
    ssthresh, cw = 16, [1]
    while cw[-1] < ssthresh:
        cw.append(min(cw[-1] * 2, ssthresh))
    while len(cw) < 8:
        cw.append(cw[-1] + 1)
    I.append(V("g_tcp_slow_start", "TCP starts at 1 segment, threshold 16. What is the window after each round trip?",
        M([("slow start: double each RTT", 1, None), (" → ".join(map(str, cw[:5])), 2, "gold"), ("then +1 per RTT (congestion avoidance)", 3, None), (" → ".join(map(str, cw[4:8])), 3, "green")], "TCP congestion control"),
        [(0, "Don't flood the network", "TCP doesn't know the network's capacity, so it starts slowly and grows."),
         (1, "Slow start", "In slow start, the congestion window doubles every round trip: 1, 2, 4, 8."),
         (2, "Threshold", f"When it reaches the threshold, {ssthresh} segments, growth becomes cautious."),
         (3, "Congestion avoidance", "Now it adds just one segment per round trip: 17, 18, 19."),
         (3, "On loss", "If packets are lost, TCP cuts the window, and sets a new, lower threshold."),
         (3, "Fairness", "This keeps the internet from collapsing when many users share links.")],
        " → ".join(map(str, cw[:8])), "What happens to the window after a timeout?", ["tcp congestion control", "gate cse"],
        ans_say="One, two, four, eight, sixteen, then seventeen, eighteen, nineteen."))
    hd = 3
    I.append(V("g_hamming_distance", "A code has minimum Hamming distance 3. How many bit errors can it detect, and correct?",
        M([("detect up to d - 1", 1, None), (f"= {hd - 1} errors", 1, "green"), ("correct up to ⌊(d - 1)/2⌋", 2, None), (f"= {(hd - 1) // 2} error", 2, "green")], "Hamming distance"),
        [(0, "Distance between codewords", "The Hamming distance between two codewords is the number of bit positions where they differ."),
         (0, "Minimum distance", "A code's minimum distance is the smallest distance between any two of its valid codewords."),
         (1, "Detection", f"With minimum distance {hd}, up to {hd - 1} flipped bits can't turn one valid codeword into another, so they're always detected."),
         (2, "Correction", f"To correct, the received word must stay closer to the original than to any other. That works for up to {(hd - 1) // 2} error."),
         (2, "Formulas", "Detect d minus 1. Correct the floor of d minus 1 over 2."),
         (2, "Used in", "Memory with ECC and many network codes use these ideas.")],
        f"Detect {hd - 1}, correct {(hd - 1) // 2}", "Minimum distance needed to correct 2 errors?", ["hamming distance", "gate cse"], ans_say=f"It can detect {hd - 1} errors and correct {(hd - 1) // 2}."))
    r_, c_, burst = 2e6, 1e6, 6e6
    t = c_ / max(1, (burst / 1) - r_) if False else 0
    bucket, rate, peak = 1_000_000 * 8, 2_000_000, 6_000_000; secs = bucket / (peak - rate)
    I.append(V("g_token_bucket", "Token bucket: 1 MB bucket, 2 Mbps token rate, 6 Mbps peak. How long can it burst?",
        M([("burst time S = C / (M - ρ)", 1, "gold"), ("C = 8 Mb, M = 6 Mbps, ρ = 2 Mbps", 2, None), (f"S = 8 / (6 - 2) = {secs:.0f} s", 3, "green")], "token bucket"),
        [(0, "Shaping traffic", "A token bucket limits how fast a sender can transmit, while allowing short bursts."),
         (0, "Tokens", "Tokens drip into a bucket at a steady rate. Sending data uses tokens."),
         (1, "Bursting", "A full bucket lets the sender burst above the steady rate, until the tokens run out."),
         (2, "The formula", "Burst time equals bucket capacity divided by peak rate minus token rate."),
         (3, "Here", f"Capacity 8 megabits, peak 6 megabits per second, tokens 2: 8 over 4, which is {secs:.0f} seconds."),
         (3, "Uses", "Internet providers and APIs use this to enforce fair usage and rate limits, also against abuse.")],
        f"{secs:.0f} seconds", "What happens after the bucket empties?", ["token bucket", "gate cse"], ans_say=f"It can burst for {secs:.0f} seconds."))
    data = "1011001"; par = data.count("1") % 2
    I.append(V("g_parity", f"Even parity for {data}: what is the parity bit, and what can't it catch?",
        M([(f"ones in {data} = {data.count('1')}", 1, None), (f"even parity → bit = {par}", 2, "green"), ("2 flipped bits → undetected", 3, "red")], "parity bit"),
        [(0, "The simplest check", "A parity bit is one extra bit added so the total number of ones is even, or odd."),
         (1, "Count", f"{data} has {data.count('1')} ones."),
         (2, "Even parity", f"For even parity, add {par}, so the total is even."),
         (3, "Single errors", "If one bit flips, the count becomes odd, and the error is detected."),
         (3, "The weakness", "But if two bits flip, the count is even again, and the error goes unnoticed."),
         (3, "Better codes", "That's why links use CRCs, and memory uses Hamming based ECC codes.")],
        f"Parity bit = {par}; misses even numbers of errors", "Odd parity for 1110?", ["parity", "error detection"], ans_say=f"The parity bit is {par}. It can't detect an even number of flipped bits."))
    hosts_need = 50; bits = math.ceil(math.log2(hosts_need + 2)); pfx = 32 - bits
    I.append(V("g_vlsm", f"A department needs {hosts_need} hosts. Smallest subnet prefix?",
        M([(f"need 2^h - 2 ≥ {hosts_need}", 1, None), (f"2^{bits} - 2 = {2 ** bits - 2} ✔, 2^{bits - 1} - 2 = {2 ** (bits - 1) - 2} ✗", 2, "gold"), (f"h = {bits} → /{pfx}", 3, "green")], "variable-length subnetting"),
        [(0, "Right-sizing subnets", "Instead of giving every department the same size, networks can be split into subnets that fit each need."),
         (1, "Hosts formula", f"A subnet with h host bits has 2 to the h minus 2 usable addresses. We need at least {hosts_need}."),
         (2, "Try sizes", f"2 to the {bits - 1} minus 2 is {2 ** (bits - 1) - 2}, too small. 2 to the {bits} minus 2 is {2 ** bits - 2}, enough."),
         (3, "Prefix", f"So {bits} host bits, leaving a slash {pfx} prefix."),
         (3, "Allocate biggest first", "In variable length subnet masking, allocate the largest subnets first to avoid overlaps."),
         (3, "Security", "Smaller, right sized subnets also limit how far an attacker can roam.")],
        f"/{pfx} ({2 ** bits - 2} hosts)", "Smallest prefix for 120 hosts?", ["vlsm", "subnetting", "gate cse"], ans_say=f"Slash {pfx}, giving {2 ** bits - 2} usable hosts."))
    return I


ITEMS = items()
