import faiss
import numpy as np
import os
from tqdm import tqdm
import json
from typing import List
from test_api.call_api_emb import get_emb

if __name__ == "__main__":
    dim = 1024
    
    embs = []
    dataset_name = "private_test"
    data = json.load(open(f"./AInicorns_TheBuilder_public_v1.1/data/{dataset_name}.json"))
    with open("create_data_embedding/emb_private_test.jsonl", 'w') as f:
        for x in tqdm(data):
            question = x["question"]
            emb = get_emb(question)
            embs.append(emb)
            f.write(json.dumps(emb, ensure_ascii=False) + "\n")