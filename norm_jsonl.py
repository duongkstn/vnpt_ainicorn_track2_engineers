import json
import argparse
import os
parser = argparse.ArgumentParser(description="")
parser.add_argument("--input", "-i", type=str, required=True, help="Input file")
args = parser.parse_args()

jsonl_file = args.input


jsonl_data = {}
with open(os.path.join("results_private_test", jsonl_file), 'r') as f:
    for line in f.readlines():
        line = line.strip()
        if line == "":
            continue
        orig_line = line
        line = json.loads(line)
        jsonl_data[line["qid"]] = orig_line
order_qid = [x["qid"] for x in json.load(open("AInicorns_TheBuilder_public_v1.1/data/private_test.json"))]
new_lines = []
for qid in order_qid:
    new_lines.append(jsonl_data.get(qid, ""))
with open(os.path.join("results_private_test", jsonl_file), 'w') as f:
    f.write("\n".join(new_lines))
print("len(new_lines)", len(new_lines))