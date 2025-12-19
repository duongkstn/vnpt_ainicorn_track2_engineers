import json
import os
import re
from tqdm import tqdm
import pandas as pd
import requests

model_name2model_code = {
    "LLM large": "vnptai-hackathon-large",
    "LLM small": "vnptai-hackathon-small",
}
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

api_keys = json.load(open(os.path.join(parent_dir, "api-keys.json")))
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
json_data = {
    'model': model_code_,
    'messages': [
        {
            'role': 'user',
            'content': 'Hi, VNPT AI.',
        },
    ],
    'temperature': 0.0,
    'seed': 1211,
    'response_format': {"type": "json_object"}
    # 'top_p': 1.0,
    # 'top_k': 20,
    # 'n': 1,
    # 'max_completion_tokens': 10,
}

response = requests.post(url, headers=headers, json=json_data)
print(type(response.json()['choices'][0]['message']['content']))
print(response.json()['choices'][0]['message']['content'])
"""
Chào bạn! 😊  
Tôi là VNPT AI, trợ lý ảo được phát triển bởi công ty VNPT AI - chi nhánh của Tập đoàn Bưu Chính Viễn Thông Việt Nam (VNPT).  

Tôi ở đây để hỗ trợ bạn với mọi câu hỏi, từ thông tin kỹ thuật, dịch vụ viễn thông, đến các chủ đề thường ngày như học tập, công việc, hay thậm chí là chỉ cần một lời chào thân thiện!  

Bạn cần giúp gì hôm nay? 🚀
"""

"""
curl --location \
'https://api.idg.vnpt.vn/data-service/v1/chat/completions/vnptai-hackathon-small' \
--header 'Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0cmFuc2FjdGlvbl9pZCI6IjkxYzg4ODVjLTk4ZWMtNDkxZC04NTk5LTUwMGI2MjBkM2Q4ZCIsInN1YiI6Ijg0NmE1OWEwLWM0NDItMTFlYi1iZjZlLTZiNGM1M2U0MjRjMyIsImF1ZCI6WyJyZXN0c2VydmljZSJdLCJ1c2VyX25hbWUiOiJuZ3V5ZW5kdW9uZ3lodEBnbWFpbC5jb20iLCJzY29wZSI6WyJyZWFkIl0sImlzcyI6Imh0dHBzOi8vbG9jYWxob3N0IiwibmFtZSI6Im5ndXllbmR1b25neWh0QGdtYWlsLmNvbSIsInV1aWRfYWNjb3VudCI6Ijg0NmE1OWEwLWM0NDItMTFlYi1iZjZlLTZiNGM1M2U0MjRjMyIsImF1dGhvcml0aWVzIjpbIlVTRVIiLCJUUkFDS18yIl0sImp0aSI6ImM1MmJjYWMzLWZiZDMtNGJkNS1hYjZhLWZlZjgwNDFlZDQwOCIsImNsaWVudF9pZCI6ImFkbWluYXBwIn0.dCzq2gHRy3PgCNGAocjMUVqxkfY3yHZ08wKKs2A6xTitbBcu2HHMOyUOH0T_0NYQ02sk6HzVs8ucB2lFj3vKqX84ZhPxKW-_x5r9f3fNr4325qjl4OvxnvHS6FJOghUr0bbUvaW46-lMdbhXjNLruA7VyRO8jBYzz0fiUdckg-_09GDHuPdK2WaZtc6KvCtmTOpQRNtXKhtKU2XAGTDf2ccBpXKw_kFsfFrqprA4ybRUk3FE1FZAT1pLLAH67OorpiskjIvzsSBxEmQSJ9GBw-m3pvDznggGuAeVbLfv4dxD-QcKvfv2DUfUxn0_1f_NN109XBfi2mZTvOlUNzRvmA' \
--header 'Token-id: 4525a834-4713-6f29-e063-62199f0a0f81' \
--header 'Token-key: MFwwDQYJKoZIhvcNAQEBBQADSwAwSAJBAJxEgPX/6i+/BHXTokYBilcAY5AT3GOIvbmPFppv95AJ5FdG6itwXDnwZAP6C3HEZ1mLXvRWOyXciycl82E7zkUCAwEAAQ==' \
--header 'Content-Type: application/json' \
--data '{
 "model": "vnptai_hackathon_small",
 "messages": [
 {
 "role": "user",
 "content": "Chào bạn!"
 }
 ],
 "temperature": 1.0,
 "top_p": 1.0,
 "top_k": 20,
 "n": 2,
 "max_completion_tokens": 512
}'
"""