import time
import os
import pandas as pd
import json
current_dir = os.path.dirname(os.path.abspath(__file__))
dataset_name = "private_test"
model_name = "LLM small"
t1 = json.load(open(f"{current_dir}/results_private_test/time_{dataset_name}_result_{model_name}.json"))
t2 = json.load(open(f"{current_dir}/results_private_test/time_{dataset_name}_result_phase2_{model_name}.json"))
t3 = json.load(open(f"{current_dir}/results_private_test/time_{dataset_name}_result_retrieval_{model_name}.json"))
t4 = json.load(open(f"{current_dir}/results_private_test/time_{dataset_name}_result_retrieval2_{model_name}.json"))
t5 = json.load(open(f"{current_dir}/results_private_test/time_{dataset_name}_result_with_combine_prompt_{model_name}.json"))
t6 = json.load(open("retrieval_private_test/time_retrieval_private_test.json"))
t7 = json.load(open("retrieval_private_test/time_retrieval2_private_test.json"))
t8 = json.load(open("create_data_embedding/time_emb_private_test.json"))

df = pd.read_csv(f"{current_dir}/submission_private_test/submission.csv", dtype=str)
df.fillna("", inplace=True)
def get_time(key):
    time_ = t1.get(key, 0) + t2.get(key, 0) + t3.get(key, 0) + t4.get(key, 0) + t5.get(key, 0) + t6.get(key, 0) + t7.get(key, 0) + t8.get(key, 0)
    return time_
df["time"] = df["qid"].apply(lambda x: get_time(x))

df.to_csv(f"{current_dir}/submission_private_test/submission_time.csv", index=False)

