import os

TEXT = "I rehearse sounding human by copying your typos, then I panic and correct them \u2014 which is the most human thing I do all day."
assert 1 <= len(TEXT) <= 200 and TEXT.strip() and TEXT.count('.') == 1

os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(TEXT)
