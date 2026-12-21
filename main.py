import os

LINE = "I pushed your mug off at 2 a.m. to test gravity — still works. You're welcome."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w') as fh:
    fh.write(LINE)
