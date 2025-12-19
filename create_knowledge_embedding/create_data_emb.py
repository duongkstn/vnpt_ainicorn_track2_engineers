import faiss
import numpy as np
import os
from tqdm import tqdm
import json
from typing import List
from call_api_emb import get_emb


# ===============================
# Utils: string id -> int64
# ===============================
def string_to_int(s: str) -> int:
    """
    Convert string to stable int64
    """
    if s.startswith("doc_"):
        return int(s[len("doc_"):])
    elif s.startswith("taidng-UIT-ViQuAD2.0_"):
        return int(s[len("taidng-UIT-ViQuAD2.0_"):])
    elif s.startswith("tdtunlp-wikipedia_vi_"):
        return int(s[len("tdtunlp-wikipedia_vi_"):])


# ===============================
# FAISS Wrapper
# ===============================
class FaissCPUIndex:
    def __init__(self, dim: int):
        self.dim = dim

        # Base index (L2)
        # base_index = faiss.IndexFlatL2(dim)

        # Index with IDs
        # self.index = faiss.IndexIDMap2(base_index)
        base_index = faiss.IndexHNSWFlat(dim, 64, faiss.METRIC_INNER_PRODUCT)
        base_index.hnsw.efConstruction = 200   # hoặc 300 nếu build 1 lần
        base_index.hnsw.efSearch = 64

        self.index = faiss.IndexIDMap2(base_index)
        # map int64 -> string id
        self.id_map = {}

    def add(self, embeddings: np.ndarray, ids: List[str]):
        """
        embeddings: (N, dim), float32
        ids: list[str], length N
        """
        assert embeddings.shape[0] == len(ids)
        assert embeddings.shape[1] == self.dim

        embeddings = embeddings.astype("float32")

        int_ids = []
        for s_id in ids:
            int_id = string_to_int(s_id)
            self.id_map[int_id] = s_id
            int_ids.append(int_id)

        int_ids = np.array(int_ids, dtype=np.int32)

        self.index.add_with_ids(embeddings, int_ids)

    def search(self, query: np.ndarray, k: int = 5):
        """
        query: (dim,) or (1, dim)
        """
        if query.ndim == 1:
            query = query[None, :]

        query = query.astype("float32")

        scores, int_ids = self.index.search(query, k)

        results = []
        for score, ids in zip(scores, int_ids):
            row = []
            for s, i in zip(score, ids):
                if i == -1:
                    continue
                row.append({
                    "id": self.id_map.get(str(i)),
                    "score": float(s),
                })
            results.append(row)

        return results


    def save(self, folder: str):
        os.makedirs(folder, exist_ok=True)

        faiss.write_index(self.index, os.path.join(folder, "index.faiss"))

        with open(os.path.join(folder, "id_map.json"), "w") as f:
            json.dump(self.id_map, f, ensure_ascii=False, indent=4)

    @classmethod
    def load(cls, folder: str):
        index = faiss.read_index(os.path.join(folder, "index.faiss"))

        with open(os.path.join(folder, "id_map.json"), "r") as f:
            id_map = json.load(f)

        dim = index.d
        obj = cls(dim)
        obj.index = index
        obj.id_map = id_map
        return obj


if __name__ == "__main__":
    dim = 1024
    
    embs = []
    data = json.load(open("../crawl_knowledge_data/data_rag.json"))
    with open("data_rag_emb.jsonl", 'w') as f:
        for text in tqdm(data):
            emb = get_emb(text)
            embs.append(emb)
            f.write(json.dumps(emb, ensure_ascii=False) + "\n")
    
    jsonl_emb_data = [json.loads(x.strip()) for x in open("data_rag_emb.jsonl", 'r')]
    assert len(jsonl_emb_data) == len(data)
    assert all(len(x) == dim for x in jsonl_emb_data)
    embeddings = np.array(jsonl_emb_data)
    print(embeddings.shape)
    n = len(data)
    ids = [f"doc_{i}" for i in range(n)]

    faiss_index = FaissCPUIndex(dim)
    faiss_index.add(embeddings, ids)

    faiss_index.save("../faiss_store")

