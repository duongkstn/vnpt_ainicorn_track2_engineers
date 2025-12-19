import json, os
from tqdm import tqdm
files = [
    "2.txt",
    "vd1_2.txt",
    "vd2.txt",
    "vd3.txt",
    "vd4.txt",
    "vd5.txt",
    "vd6.txt",
    "vd7.txt",
    "vd8.txt",
    "vd9.txt",
    "vd10.txt",
    "vd11.txt",
    "vd12.txt",
]

sss = "><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><"
better_prompts = []
for file in files:
    with open(file, 'r') as f:
        s = f.read()
        s = s.split(sss)
        assert len(s) == 2
        s = s[1].strip()
        # s = s.split("\n")
        # assert len(s) == 4, file
        s = json.loads(s)
        s = s["better_prompt"]
        better_prompts.append(s)
better_prompts = list(set(better_prompts))
print(len(better_prompts))
with open("better_prompts.json", 'w') as f:
    json.dump(better_prompts, f, ensure_ascii=False, indent=4)
