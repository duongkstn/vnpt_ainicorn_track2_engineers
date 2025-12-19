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
jsonl_file1 = "./results_private_test/private_test_result_LLM small.jsonl"
jsonl_file2 = "./results_private_test/private_test_result_retrieval2_LLM small.jsonl"
jsonl_file3 = "./results_private_test/private_test_result_retrieval_LLM small.jsonl"
jsonl_file4 = "./results_private_test/private_test_result_phase2_LLM small.jsonl"
jsonl_file5 = "./results_private_test/private_test_result_with_combine_prompt_LLM small.jsonl"






def most_frequent_first(lst):  # priority decrease
    counter = Counter(lst)
    max_count = max(counter.values())
    for x in lst:          # duyệt theo thứ tự ban đầu
        if counter[x] == max_count:
            return x

        
with open(jsonl_file1, 'r') as f1, open(jsonl_file2, 'r') as f2, open(jsonl_file3, 'r') as f3, open(jsonl_file4, 'r') as f4, open(jsonl_file5, 'r') as f5:
    for line1, line2, line3, line4, line5 in zip(f1.readlines(), f2.readlines(), f3.readlines(), f4.readlines(), f5.readlines()):
        # line = line.strip()
        # if line == "":
        #     continue
        # assert line1 != ""
        # assert line2 != ""
        # assert line3 != ""

        # line = line.replace("\n", " ")
        # print(line[:22])
        # if "test_0365" in line:
        #     with open("tmp.txt", 'w') as f:
        #         f.write(line)
        #     print(line)
        answers = []
        for line in [line1, line2, line3, line4, line5]:
            try:
                line = json.loads(line.strip())
                qid = line["qid"]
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
current_dir = os.path.dirname(os.path.abspath(__file__))
order_qid = [x["qid"] for x in json.load(open(f"{current_dir}/AInicorns_TheBuilder_public_v1.1/data/private_test.json"))]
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
df.to_csv(f"{current_dir}/submission_private_test/submission.csv", index=False)
