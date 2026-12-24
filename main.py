"""One-line Wi-Fi excuse.

Causality: microwave ovens leak energy around 2.45 GHz, overlapping
2.4 GHz Wi-Fi channels, so reheating food can degrade a call on that
band. The entry keeps that real mechanism and adds the household
priority twist, in exactly one line of at most 160 characters.
"""

LINE = (
    "I dropped your 12:04 call because the microwave reheating rendang "
    "shares my 2.4 GHz channel — and in this house, rendang outranks your manager."
).strip()

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and "\r" not in LINE

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
except OSError:
    pass

print(LINE)
