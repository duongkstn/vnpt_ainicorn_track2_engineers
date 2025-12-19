import faiss
import numpy as np
import os
from tqdm import tqdm
import json
import pandas as pd
from call_api_emb import get_emb


if __name__ == "__main__":
    dim = 1024
    
    embs = []
    # dataset_name = "taidng-UIT-ViQuAD2.0"
    dataset_name = "tdtunlp-wikipedia_vi"
    df = pd.read_csv(f"./crawl_knowledge_data/{dataset_name}.csv")
    with open(f"data_rag_emb_{dataset_name}2b.jsonl", 'a') as f:
        for question in tqdm(df['text'].values.tolist()[915997 + 1:]):
            emb = get_emb(question)
            # embs.append(emb)
            f.write(json.dumps({"text": question, "emb": emb}, ensure_ascii=False) + "\n")