"""Kandidat baris out-of-office lucu untuk bounty satu baris."""

CANDIDATES = [
    "Out of office: my inbox is now a museum exhibit—admire it, but please don't touch anything until I return.",
    "I'm out of office recharging my social battery; it was at 1%, and so was my patience for meetings.",
    "Out of office: currently offline in real life, where the Wi-Fi is weak but the snacks are excellent.",
]


def pick() -> str:
    """Pilih kandidat terkuat: kontras offline/Wi-Fi/snacks paling ringkas dan jelas."""
    return CANDIDATES[2]


LINE = pick()
