import faiss
import numpy as np
import os
from tqdm import tqdm
import json
from typing import List
from call_api_emb import get_emb
from create_data_emb import FaissCPUIndex

if __name__ == "__main__":
    dim = 1024
    
    embs = []
    data = json.load(open("../crawl_knowledge_data/data_rag.json"))
    
    jsonl_emb_data = [json.loads(x.strip()) for x in open("../create_knowledge_embedding/data_rag_emb.jsonl", 'r')]
    assert len(jsonl_emb_data) == len(data)
    assert all(len(x) == dim for x in jsonl_emb_data)    
    n = len(data)
    ids = [f"doc_{i}" for i in range(n)]

    with open("../create_knowledge_embedding/data_rag_emb_taidng-UIT-ViQuAD2.0.jsonl", 'r') as f:
        dem = n
        for line in f.readlines():
            line = line.strip()
            if line == "":
                continue
            line = json.loads(line)
            jsonl_emb_data.append(line["emb"])
            ids.append(f"taidng-UIT-ViQuAD2.0_{dem}")
            dem += 1
    print('done1')

    with open("../create_knowledge_embedding/data_rag_emb_tdtunlp-wikipedia_vi2.jsonl", 'r') as f:

        for line in f.readlines():
            line = line.strip()
            if line == "":
                continue
            line = json.loads(line)
            jsonl_emb_data.append(line["emb"])
            ids.append(f"tdtunlp-wikipedia_vi_{dem}")
            dem += 1
    print('done2')

    with open("../create_knowledge_embedding/data_rag_emb_tdtunlp-wikipedia_vi2b.jsonl", 'r') as f:

        for line in f.readlines():
            line = line.strip()
            if line == "":
                continue
            line = json.loads(line)
            jsonl_emb_data.append(line["emb"])
            ids.append(f"tdtunlp-wikipedia_vi_{dem}")
            dem += 1
    print('done3')

    with open("../create_knowledge_embedding/data_rag_emb_tdtunlp-wikipedia_vi2c.jsonl", 'r') as f:

        for line in f.readlines():
            line = line.strip()
            if line == "":
                continue
            line = json.loads(line)
            jsonl_emb_data.append(line["emb"])
            ids.append(f"tdtunlp-wikipedia_vi_{dem}")
            dem += 1
    print('done4')
    embeddings = np.array(jsonl_emb_data)
    print('done5')
    print(embeddings.shape)

    faiss_index = FaissCPUIndex(dim)
    faiss_index.add(embeddings, ids)

    faiss_index.save("../faiss_store_with_taidng-UIT-ViQuAD2.0_tdtunlp-wikipedia_vi_2bc")

