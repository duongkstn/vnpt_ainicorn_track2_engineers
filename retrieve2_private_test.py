import faiss
import numpy as np
import os
from tqdm import tqdm
import json
from typing import List
from test_api.call_api_emb import get_emb
from utils_faiss import FaissCPUIndex
import time
def retrieve(faiss_index, text):
    text = text.strip()
    emb = get_emb(text)
    embeddings = np.array([emb])
    results = faiss_index.search(embeddings, k=100)
    return results[0]

def retrieve_emb(faiss_index, emb):
    embeddings = np.array([emb])
    results = faiss_index.search(embeddings, k=100)
    return results[0]

    
if __name__ == "__main__":
    # faiss_index = FaissCPUIndex.load("faiss_store")
    faiss_index = FaissCPUIndex.load("faiss_store_with_taidng-UIT-ViQuAD2.0_tdtunlp-wikipedia_vi")
    print("done load", faiss_index)
    # print(faiss_index.id_map)
    # retrieve(faiss_index, "xin chao")

    # data_rag = json.load(open("data_rag.json"))

    dataset_name = "private_test"
    data = json.load(open(f"AInicorns_TheBuilder_public_v1.1/data/{dataset_name}.json"))
    data_emb = [json.loads(x) for x in open("create_data_embedding/emb_private_test.jsonl").readlines()]
    assert len(data) == len(data_emb)
    retrieval_results = []
    count = 0
    times = {}
    for i, (emb, elem) in tqdm(enumerate(zip(data_emb, data))):
        start = time.time()
        retrieved = retrieve_emb(faiss_index, emb)
        
        
        # print(retrieved[-1]["score"])
        accepted = [x for x in retrieved[:3] if x["score"] > 0.6]
        end = time.time()
        times[elem["qid"]] = end - start
        
        if len(accepted) == 0:
            continue
        retrieval_results.append({
            "qid": elem["qid"],
            "retrieval": accepted
        })
        count += 1
        # print('*' * 100)
        # print(data[i])
        # print('>' * 20)
        # print(accepted)
        # for x in accepted:
        #     id = x["id"]
        #     # assert id.startswith("doc_")
        #     id = id.split("_")[-1]
        #     id = int(id)
        #     print('-' * 10)
        #     print(data_rag[id])
    print(count)      
    os.makedirs("retrieval_private_test", exist_ok=True)   
    with open("retrieval_private_test/retrieval2_private_test.jsonl", 'w') as f:
        for result in retrieval_results:
            f.write(json.dumps(result, ensure_ascii=False) + "\n")
    with open("retrieval_private_test/time_retrieval2_private_test.json", 'w') as f:
        json.dump(times, f, indent=4, ensure_ascii=False)

