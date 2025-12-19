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

model_name = "LLM large"
model_code = model_name2model_code[model_name]
model_code_ = model_code.replace("-", "_")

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
"""You are prompt optimization expert.
Given the original prompt and the suggested refined prompts.
Your task is to synthesize a single final prompt by integrating the useful instructions, constraints, and clarifications from multiple refined prompts.
<original prompt>
{original_prompt}
</original prompt>
<refined prompts>
{refined_prompts}
</refined prompts>

###
Instructions:
1. The final prompt must include <question> and <choices> exclusively, without introducing any extra tags.
2. Extract the key improvements, corrections, and additional constraints introduced in each refined prompt.
3. Merge overlapping or complementary ideas across refined prompts into a coherent, unified instruction set.
4. Resolve conflicts by prioritizing instructions that improve clarity, correctness, and task performance.
5. The final prompt should has instruction in 1. , 2., 3. ...

Please write the final prompt (in English).
Return the result in exactly JSON format:
{{
    "improvement_reasoning": "<your reasoning>",
    "final_prompt": "<final synthesized prompt in English>"
}}
"""

if __name__ == "__main__":
    better_prompts = json.load(open("./refine_prompts/better_prompts.json"))
    sep = f"\n{'*' * 10}\n"
    better_prompts = sep.join(better_prompts)

    prompt = prompt_template.format(original_prompt=prompt_template_old, refined_prompts=better_prompts)
    # print(prompt)

    response = call_api(prompt)
    print(response)
    with open("./combine_prompts/large-1.txt", 'w') as f:
        f.write(response)