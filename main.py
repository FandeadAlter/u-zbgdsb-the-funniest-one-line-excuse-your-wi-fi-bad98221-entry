LINE = (
    "I dropped your 12:04 call because the microwave reheating rendang "
    "shares my 2.4 GHz channel — and in this house, rendang outranks your manager."
)

assert 1 <= len(LINE) <= 160 and "\n" not in LINE

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
except OSError:
    pass

print(LINE)
