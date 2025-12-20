import faiss
import numpy as np
import os
from tqdm import tqdm
import json
from typing import List
from test_api.call_api_emb import get_emb
import time
if __name__ == "__main__":
    dim = 1024
    
    embs = []
    dataset_name = "private_test"
    data = json.load(open(f"./AInicorns_TheBuilder_public_v1.1/data/{dataset_name}.json"))
    times = {}
    with open("create_data_embedding/emb_private_test.jsonl", 'w') as f:
        for x in tqdm(data):
            start = time.time()
            question = x["question"]
            emb = get_emb(question)
            end = time.time()
            times[x["qid"]] = end - start
            embs.append(emb)
            f.write(json.dumps(emb, ensure_ascii=False) + "\n")
    with open("create_data_embedding/time_emb_private_test.json", 'w') as f:
        json.dump(times, f, indent=4, ensure_ascii=False)