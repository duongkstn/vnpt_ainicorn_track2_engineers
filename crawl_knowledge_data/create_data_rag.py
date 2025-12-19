import os
import json
import pandas as pd
from tqdm import tqdm
def is_ok(text):
    text = text.lower()
    if "đoạn thông tin" in text:
        return False
    if "đoạn văn" in text:
        return False
    if "tiêu đề" in text:
        return False
    if "title" in text:
        return False
    for s in ["1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "I.", "II.", "III.", "IV.", "V.", "VI.", "VII.", "VIII.", "IX.", "X."]:
        if text.startswith(s.lower()):
            return False
    if len(text) < 40:
        return False
    if not any(c.isalpha() for c in text):
        return False
    return True
def create_data_val():
    dataset_name = "val"
    data = json.load(open(f"AInicorns_TheBuilder_public_v1.1/data/{dataset_name}.json"))

    collect_data = []
    for x in tqdm(data):
        qid = x["qid"]
        question = x["question"]
        orig_parts = question.split("\n")

        parts = orig_parts[:-1].copy() # remove question
        parts = [x.strip() for x in parts if x != ""]
        parts = [x for x in parts if is_ok(x) ]

        parts_three = ["\n".join(parts[i:i+3]) for i in range(len(parts) - 2)]

        collect_data.extend(parts + parts_three)
    with open("data_rag.json", 'w') as f:
        json.dump(collect_data, f, indent=4, ensure_ascii=False)
    
    with open("data_rag.jsonl", 'w') as f:
        for i, x in enumerate(collect_data):
            line = {
                "id": f"doc_{i}",
                "text": x
            }
            f.write(json.dumps(line, ensure_ascii=False) + "\n")

create_data_val()


