"""Entry for make.fun: Defend Your Weirdest Food Combo in One Line. Writes the entry to /output/entry.txt."""
import os
ENTRY = "Pickles in a milkshake work: the cold crunch cuts the sweet, the brine wakes the cream up, and the dare tastes better than the doubt."
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
    fh.write(ENTRY)
print('wrote', len(ENTRY), 'characters')
