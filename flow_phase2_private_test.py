import json
import os
import re
from tqdm import tqdm
import pandas as pd
import requests
import string
import time

model_name2model_code = {
    "LLM large": "vnptai-hackathon-large",
    "LLM small": "vnptai-hackathon-small",
}
api_keys = json.load(open("api-keys.json"))
api_keys = {x["llmApiName"]: x for x in api_keys}

model_name = "LLM small"
model_code = model_name2model_code[model_name]
model_code_ = model_code.replace("-", "_")

# print(model_code)
# print(model_code_)
# print(api_keys[model_name])

url = f'https://api.idg.vnpt.vn/data-service/v1/chat/completions/{model_code}'

headers = {
    'Authorization': api_keys[model_name]["authorization"],
    'Token-id': api_keys[model_name]["tokenId"],
    'Token-key': api_keys[model_name]["tokenKey"],
    'Content-Type': 'application/json',
}
prompt_template = """Given the following question, choices and solution.
<question>
{question}
</question>

<choices>
{choices}
</choices>

<solution>
{solution}
</solution>

Your task is to thoroughly evaluate the provided solution step-by-step:
1. Verify whether the reasoning and final conclusion are correct.
2. If you find any mistake, correct the reasoning and determine the correct answer.
3. Base your evaluation strictly on the given question and choices.
Your final answer must be one letter from {abcd}. Put this letter only in the "choice" field

Return the result in exactly JSON format:

{{
    "answer": "<your reasoning>",
    "choice": "{abcd}"
}}
"""

def call_api(prompt):
    json_data = {
        'model': model_code_,
        'messages': [
            {
                'role': 'user',
                'content': prompt,
            },
        ],
        # 'temperature': 1.0,
        # 'top_p': 1.0,
        # 'top_k': 20,
        # 'n': 1,
        # 'max_completion_tokens': 10,
    }
    try:
        response = requests.post(url, headers=headers, json=json_data)
        
        response = response.json()
        # print(response)
        response = response['choices'][0]['message']['content']
    except:
        response = ""
    return response


def simple_query_phase2(question, choices, solution):
    ascii_ = string.ascii_uppercase[:len(choices)]
    abcd = "/".join(ascii_)

    choices = [" ".join(x.split()) for x in choices]
    choices = "\n".join([f"{ascii_[i]}: {x}" for i, x in enumerate(choices)])
    prompt = prompt_template.format(question=question, 
                                    choices=choices, 
                                    solution=solution, 
                                    abcd=abcd)
    response = call_api(prompt)

    return response



if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_name = "private_test"
    data = json.load(open(f"{current_dir}/AInicorns_TheBuilder_public_v1.1/data/{dataset_name}.json"))
    data = []
    with open(f"{current_dir}/results_private_test/{dataset_name}_result_{model_name}.jsonl", 'r') as f:
        for line in f.readlines():
            line = line.strip()
            if line == "":
                continue
            line = json.loads(line)
            data.append(line)
    jsonl_file = f"{current_dir}/results_private_test/{dataset_name}_result_phase2_{model_name}.jsonl"
    time_file = f"{current_dir}/results_private_test/time_{dataset_name}_result_phase2_{model_name}.json"
    appeared_qid = []
    lines_ok = []

    if os.path.isfile(jsonl_file):
        with open(jsonl_file, 'r') as f:
            for original_line in f.readlines():
                original_line = original_line.strip()
                if original_line == "":
                    continue
                try:
                    line = json.loads(original_line)
                    if line["answer"] != "":
                        appeared_qid.append(line["qid"])
                        lines_ok.append(original_line)
                except:
                    continue
                
    print(len(lines_ok))
    
    with open(jsonl_file, 'w') as f:
        f.write("\n".join(lines_ok))
        f.write("\n")
    # exit(0)
    times = {}
    with open(jsonl_file, 'a') as f:
        for x in tqdm(data):
            qid = x["qid"]
            if qid in appeared_qid:
                print(f"skip {qid}")
                continue
            question = x["question"]
            choices = x["choices"]
            solution = x["answer"]
            start = time.time()
            answer = simple_query_phase2(question, choices, solution)
            end = time.time()
            times[qid] = end - start
            d = x.copy()
            d["answer"] = answer
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    with open(time_file, 'w') as f:
        json.dump(times, f, indent=4, ensure_ascii=False)