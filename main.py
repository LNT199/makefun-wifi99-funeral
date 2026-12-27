"""Print the router's excuse and write it to /output/entry.txt when possible."""

ENTRY = "Daniel, at 98% you told Mum, 'the router's dying anyway,' so at 99% I died on cue. The last 1% is my funeral — you're giving the speech."

print(ENTRY)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
