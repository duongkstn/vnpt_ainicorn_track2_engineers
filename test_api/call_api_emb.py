import json
import os
import re
from tqdm import tqdm
import pandas as pd
import requests

model_name2model_code = {
    "LLM large": "vnptai-hackathon-large",
    "LLM small": "vnptai-hackathon-small",
    "LLM embedings": "vnptai-hackathon-embedding"
}
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

api_keys = json.load(open(os.path.join(parent_dir, "api-keys.json")))
api_keys = {x["llmApiName"]: x for x in api_keys}

model_name = "LLM embedings"
model_code = model_name2model_code[model_name]
model_code_ = model_code.replace("-", "_")

# print(model_code)
# print(model_code_)
# print(api_keys[model_name])

url = f'https://api.idg.vnpt.vn/data-service/{model_code}'

headers = {
    'Authorization': api_keys[model_name]["authorization"],
    'Token-id': api_keys[model_name]["tokenId"],
    'Token-key': api_keys[model_name]["tokenKey"],
    'Content-Type': 'application/json',
}
def get_emb(text):
    json_data = {
        'model': model_code_,
        'input': text,
        'encoding_format': "float"
    }
    try:
        response = requests.post(url, headers=headers, json=json_data)
        return response.json()['data'][0]['embedding']
    except:
        return None
if __name__ == "__main__":
    print(get_emb( "Pecetto di Valenza là một đô thị ở tỉnh Alessandria trong vùng Piedmont của Italia, có vị trí cách khoảng 80 km về phía đông của Torino và khoảng 8 km về phía đông bắc của Alessandria. Tại thời điểm ngày 31 tháng 12 năm 2004, đô thị này có dân số 1.322 người và diện tích là 11,4 km².\nPecetto di Valenza giáp các đô thị: Alessandria, Bassignana, Montecastello, Pietra Marazzi, và Valenza."))