import json
import os
import re
from tqdm import tqdm
import pandas as pd
import requests
import string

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
prompt_template_old = """Given the following question and choices.
<question>
{{question}}
</question>

<choices>
{{choices}}
</choices>

Think step-by-step and provide your reasoning in the "answer" field.  
Your final answer must be one letter from {{abcd}}. Put this letter only in the "choice" field

Return the result in exactly JSON format:

{{
    "answer": "<your reasoning>",
    "choice": "{{abcd}}"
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

prompt_template = \
"""I am trying to write a multiple-choice question answering prompt.
The current prompt is:
<prompt>
{prompt_template_old}
</prompt>
But this prompt gets the following example wrong:
<example>
{wrong_example}
</example>
After identifying this typical example, please provide some reasons why the prompt could have gotten this example wrong.
"""

prompt_refine_template = \
"""You are prompt optimization expert.
The current prompt is:
<prompt>
{prompt_template_old}
</prompt>
Here are some valuable feedbacks based on an example:
<feedback>
{feedback}
</feedback>
Based on this information, please rewrite a better prompt (in English).

It is noted that the better prompt should have explicit and concrete instructions derived from feedback, 
focusing on generalizable error patterns avoiding overfitting the prompt to any single failed example.

The better prompt must include <question> and <choices> exclusively, without introducing any extra tags.
The better prompt should prioritize improving the reasoning process based on question and choices instead of relying on other context.
Do not inject example information into the better prompt.
Please give improvement prompt instruction in 1. , 2., 3. ...

Return the result in exactly JSON format:
{{
    "improvement_reasoning": "<your reasoning>",
    "better_prompt": "<better prompt in English>"
}}

"""

def format_wrong_example(example, solution):
    choices = example["choices"]
    ascii_ = string.ascii_uppercase[:len(choices)]
    abcd = "/".join(ascii_)

    choices = [" ".join(x.split()) for x in choices]
    choices = "\n".join([f"{ascii_[i]}: {x}" for i, x in enumerate(choices)])

    s = """ \
<question>
{question}
</question>

<choices>
{choices}
</choices>

<wrong solution>
{solution}
</wrong solution>
""".format(question=example['question'], choices=choices, solution=solution)
    return s

def create_refine_prompt():
    model_name = "LLM small"
    dataset_name = "val"
    jsonl_file = f"{dataset_name}_result_{model_name}.jsonl"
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
    wrong_examples = []
    for key in list(data.keys()):
        label = data[key]["answer"]
        try:
            pred = jsonl_data[key]["answer"]
            pred = json.loads(pred)
            solution = pred["answer"]
            pred = pred["choice"]
        except:
            pred = "A"
            solution = ""
        if pred != label:
            wrong_example = format_wrong_example(data[key], solution=solution)
            
            wrong_examples.append(wrong_example)
        
    dem = 4
    for wrong_example in tqdm(wrong_examples[4:]):
        prompt = prompt_template.format(
            prompt_template_old=prompt_template_old,
            wrong_example=wrong_example
        )
        feedback = call_api(prompt)
        print(feedback)
        print('><' * 50)
        
        prompt = prompt_refine_template.format(
            prompt_template_old=prompt_template_old,
            feedback=feedback
        )
        new_prompt = call_api(prompt)
        print(new_prompt)

        with open(f"./refine_prompts/vd{dem}.txt", 'w') as f:
            f.write(feedback + "\n" + '><' * 50 + "\n" + new_prompt)
        dem += 1

if __name__ == "__main__":
    create_refine_prompt()
