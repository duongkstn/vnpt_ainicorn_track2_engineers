import os
import json
from tqdm import tqdm

if __name__ == "__main__":
    model_name = "LLM small"
    dataset_name = "val"
    # jsonl_file = f"{dataset_name}_result_{model_name}.jsonl"
    # jsonl_file = f"{dataset_name}_result_with_combine_prompt_{model_name}.jsonl"
    jsonl_file = f"{dataset_name}_result_phase2_{model_name}.jsonl"
    
    data = json.load(open(f"AInicorns_TheBuilder_public_v1.1/data/{dataset_name}.json"))
    data = {x["qid"]: x for x in data}


    jsonl_data = {}
    with open(jsonl_file, 'r') as f:
        for line in f.readlines():
            line = line.strip()
            if line == "":
                continue
            line = json.loads(line)
            jsonl_data[line["qid"]] = line
    
    assert sorted(list(data.keys())) == sorted(list(jsonl_data.keys()))
    acc = 0
    for key in list(data.keys()):
        label = data[key]["answer"]
        try:
            pred = jsonl_data[key]["answer"]
            pred = json.loads(pred)["choice"]
        except:
            import re, string
            try:
                abcd = "|".join(string.ascii_uppercase[:len(jsonl_data[key]["choices"])])
                # print(re.search(fr"""choice\"\:\s\"({abcd})\"""", jsonl_data[key]["answer"]).group(1))
                pred = re.search(fr"""choice\"\:\s\"({abcd})\"""", jsonl_data[key]["answer"]).group(1)
            except:
                pred = "A"
        
        acc += (pred == label)
        if pred != label:
            print('>' * 100)
            print(data[key]["question"])
    print(acc, len(data), acc / len(data))  # (80, 93) 0.8602
    


