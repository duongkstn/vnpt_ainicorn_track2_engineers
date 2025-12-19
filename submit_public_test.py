import os
import json
import pandas as pd
from tqdm import tqdm

def extract_answer(line):
    answer = line.strip()
    try:
        answer = json.loads(answer)
        answer = answer["choice"]
        answer = answer.strip()
        if len(answer) != 1:
            answer = "A"
        else:
            answer = answer.upper()

    except:
        answer = "A"
    return answer

data = []
result = {}
# jsonl_file = "test_result_LLM small.jsonl"
# jsonl_file = "test_result_with_combine_prompt_LLM small.jsonl"
# jsonl_file = "test_result_phase2_LLM small.jsonl"
# jsonl_file = "test_result_LLM large.jsonl"  # Nat
# jsonl_file = "test_result_retrieval_LLM small.jsonl"
jsonl_file = "test_result_retrieval2_LLM small.jsonl"
with open(os.path.join("./results_public_test", jsonl_file), 'r') as f:
    for line in f.readlines():
        line = line.strip()
        if line == "":
            continue
        # line = line.replace("\n", " ")
        # print(line[:22])
        # if "test_0365" in line:
        #     with open("tmp.txt", 'w') as f:
        #         f.write(line)
        #     print(line)
        line = json.loads(line)
        qid = line["qid"]
        try:
            answer = line["answer"]
            answer = json.loads(answer)
            answer = answer["choice"]
            answer = answer.strip()
            if len(answer) != 1:
                answer = "A"
            else:
                answer = answer.upper()

        except:
            answer = "A"

        if line["qid"] not in result:
            result[line["qid"]] = {
                "qid": line["qid"],
                "answer": answer
            }

order_qid = [x["qid"] for x in json.load(open("./AInicorns_TheBuilder_public_v1.1/data/test.json"))]
df = []
for qid in order_qid:
    if qid in result:
        df.append(result[qid])
    else:
        df.append({
            "qid": qid,
            "answer": "A"
        })

df = pd.DataFrame(df)
df.to_csv(f"./submission_public_test/submission_{jsonl_file}.csv", index=False)
