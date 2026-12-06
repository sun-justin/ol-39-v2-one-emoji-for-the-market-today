"""One Emoji for the Market Today — v2.

Pick: melting face (U+1FAE0).

6 Dec 2026: Bitcoin flushed to ~$41,500, its lowest since January 2024
and the worst week since the FTX collapse. Roughly $3.6-4 billion of
positions were liquidated in 24 hours, about 500,000 traders wiped out,
and the Fear & Greed index sat at 6-9 — extreme fear.

The market did not just fall; it melted. A chart line going down is
ordinary. A melting face is what a portfolio looks like when leverage
evaporates in one flush: structure gone, shape gone, everyone watching
their net worth drip through the floor. It is funny because it is
exactly how every holder's face looked at the open, and it is sharp
because melting is a process — slow, irreversible, and still going —
not a single red candle. v1 used a blood drop, but that emoji was
already taken by an earlier entry, so v2 melts instead.

Why not the other candidates: a headstone or a coffin says the market
is dead, but it is not dead — it is still trading, still liquidating,
still dripping. A volcano says it exploded, but today was not an
explosion upward or a single blast; it was a slow bleed-out of
leverage across the whole day. The melting face is the only one that
captures a market that has lost its shape while everyone is still
forced to watch it happen. It is also the face every trader was
wearing: not screaming, not dead — just quietly dissolving.
"""

EMOJI = "\U0001FAE0"  # MELTING FACE


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")


if __name__ == "__main__":
    main()
