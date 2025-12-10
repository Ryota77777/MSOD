import re
from collections import Counter
import json

path = "openning\\alice.txt"

with open(path,"r",encoding='utf-8') as f:
    text = f.read()

text = text.lower()
words = re.findall(r"[a-z]+(?:'[a-z]+)?", text)
counter = Counter(words)
sorted_items = sorted(counter.items(), key=lambda kv: kv[1], reverse=True)
word_dict_sorted = {word: count for word, count in sorted_items}

with open("alice_word_counts.json", 'w', encoding="utf-8") as f:
    json.dump(word_dict_sorted, f, ensure_ascii=False, indent=2)

