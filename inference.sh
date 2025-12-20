#!/bin/bash
# sudo docker run --gpus all -v $(pwd)/data:/code/AInicorns_TheBuilder_public_v1.1/data -v $(pwd)/logging/results_private_test:/code/results_private_test -v $(pwd)/logging/submission_private_test:/code/submission_private_test -v $(pwd)/logging/create_data_embedding:/code/create_data_embedding -v $(pwd)/logging/retrieval_private_test:/code/retrieval_private_test engineers_submission:latest
echo "INFERENCE - TEAM: ENGINEERS . !"
cat api-keys.json

# cp -r /code/private_test.json /code/AInicorns_TheBuilder_public_v1.1/data
echo ">>> run flow_basic_private_test.py"
python3 flow_basic_private_test.py
echo ">>> run norm_jsonl.py"
python3 norm_jsonl.py -i "private_test_result_LLM small.jsonl"

echo ">>> run flow_phase2_private_test.py"
python3 flow_phase2_private_test.py
echo ">>> run norm_jsonl.py"
python3 norm_jsonl.py -i "private_test_result_phase2_LLM small.jsonl"

echo ">>> run flow_with_combine_prompt_private_test.py"
python3 flow_with_combine_prompt_private_test.py
echo ">>> run norm_jsonl.py"
python3 norm_jsonl.py -i "private_test_result_with_combine_prompt_LLM small.jsonl"

echo ">>>run create_data_emb_private_test.py"
python3 create_data_emb_private_test.py

echo ">>>run retrieve_private_test.py"
python3 retrieve_private_test.py

echo ">>> flow_retrieval_private_test.py"
python3 flow_retrieval_private_test.py
echo ">>> run norm_jsonl.py"
python3 norm_jsonl.py -i "private_test_result_retrieval_LLM small.jsonl"


echo ">>>run retrieve2_private_test.py"
python3 retrieve2_private_test.py

echo ">>> flow_retrieval2_private_test.py"
python3 flow_retrieval2_private_test.py
echo ">>> run norm_jsonl.py"
python3 norm_jsonl.py -i "private_test_result_retrieval2_LLM small.jsonl"



echo ">>> run submit_ensemble_private_test.py ."
python3 submit_ensemble_private_test.py

echo ">>> run submit_time.py ."
python3 submit_time.py

echo "FINISHED INFERENCE - TEAM: ENGINEERS . !"
