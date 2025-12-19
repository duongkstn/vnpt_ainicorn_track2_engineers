import os
import json
import pandas as pd
from tqdm import tqdm
from collections import Counter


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
jsonl_file1 = "./results_public_test/test_result_LLM small.jsonl"
jsonl_file2 = "./results_public_test/test_result_with_combine_prompt_LLM small.jsonl"
jsonl_file3 = "./results_public_test/test_result_phase2_LLM small.jsonl"



def most_frequent_first(lst):
    counter = Counter(lst)
    max_count = max(counter.values())
    for x in lst:          # duyệt theo thứ tự ban đầu
        if counter[x] == max_count:
            return x
        
with open(jsonl_file1, 'r') as f1, open(jsonl_file2, 'r') as f2, open(jsonl_file3, 'r') as f3:
    for line1, line2, line3 in zip(f1.readlines(), f2.readlines(), f3.readlines()):
        # line = line.strip()
        # if line == "":
        #     continue
        assert line1 != ""
        assert line2 != ""
        assert line3 != ""

        # line = line.replace("\n", " ")
        # print(line[:22])
        # if "test_0365" in line:
        #     with open("tmp.txt", 'w') as f:
        #         f.write(line)
        #     print(line)
        answers = []
        for line in [line1, line2, line3]:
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
            
            answers.append(answer)
        answer = most_frequent_first(answers)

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
df.to_csv(f"./submission_public_test/submission_ensemble3.csv", index=False)
