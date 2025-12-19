import os
import json
import pandas as pd
from tqdm import tqdm
import argparse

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

parser = argparse.ArgumentParser(description="")
parser.add_argument("--input", "-i", type=str, required=True, help="Input file")
args = parser.parse_args()

jsonl_file = args.input
with open(os.path.join("./results_private_test", jsonl_file), 'r') as f:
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
