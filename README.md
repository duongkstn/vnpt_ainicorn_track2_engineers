# VNPT AInicorn Solution Track 2 - team Engineers 

Competition: https://vnptai.io/age-of-ainicorns (Track 2 - The builder)

Team: Engineers - Dao Nguyen Duong (duongkstn)

Docker Hub Link: https://hub.docker.com/r/duongkstn/engineers_submission

# I. Cách làm
- Chạy flow hỏi đáp cơ bản
- Chạy flow retrieval (2 version)
- Chạy flow phase2 (bước sau của flow hỏi đáp cơ bản): Yêu cầu LLM re-evaluate lại câu trả lời
- Chạy flow hỏi đáp với prompt optimization
- Ensemble kết quả
## 1. Flow hỏi đáp cơ bản
**Các file inference**: `flow_basic_{public|private}_test.py`.

Nhận đầu vào là câu hỏi question, các lựa chọn choices, yêu cầu model reasoning câu trả lời và trả về kết quả cuối cùng

## 2. Flow retrieval
**Các file inference**: `create_data_emb_{public|private}_test.py`, `retrieve_{public|private}_test.py`, `flow_retrieval_{public|private}_test.py`, `retrieve2_{public|private}_test.py`, `flow_retrieval2_{public|private}_test.py`

Các file này tương ứng với các bước:
- Tính toán embedding vector của tập dữ liệu test (public và private) (các file `create_data_emb_...`)
- Search embedding trong Vector DB (các file `retrieve...` và `retrieve2...`)
- Hỏi đáp dựa trên kết quả search được và đưa ra kết quả cuối cùng (các file `flow_...`)

### 2.1 Vector database
Đội chơi sử dụng 2 vector database, mỗi vector 1024 chiều như `LLM embedding` của API cuộc thi, mỗi vector db đều lưu dưới định dạng của thư viện `faiss`.

Cách xây dựng database:
- Từ tập `val` xây database các đoạn văn (Xem folder `crawl_knowledge_data`, các file `create_data_rag.py` và `data_rag.jsonl`)
- Từ tập `taidng/UIT-ViQuAD2.0` (https://huggingface.co/datasets/taidng/UIT-ViQuAD2.0) public của huggingface (Xem file `create_data_rag2.py`)
- Từ một phần của tập `tdtunlp/wikipedia_vi` (https://huggingface.co/datasets/vietgpt/wikipedia_vi) public của huggingface (Gồm những data của wikipedia việt nam) (Xem file `create_data_rag2.py`)

Cách xây dựng vector database:

Trong folder `create_knowledge_embedding`, chạy các file `create_data_emb.py` và `create_data_emb_additional.py` để dump ra các vector tương ứng với các đoạn văn, lưu kết quả trong các file JSONL: `data_rag_emb.jsonl`, `data_rag_emb_taidng-UIT-ViQuAD2.0.jsonl`, `data_rag_emb_tdtunlp-wikipedia_vi.jsonl`, `data_rag_emb_tdtunlp-wikipedia_vi2.jsonl` (Chú ý vì data `tdtunlp/wikipedia_vi` là vô cùng nhiều nên đội chơi phải chia ra thành các lần chạy)

Từ các vector thu thập được, chạy các file `build_db_vec.py` và `build_db_vec2.py` trong folder `build_vector_db`:
- File đầu tiên sẽ build faiss db từ tập `val` và tập `taidng/UIT-ViQuAD2.0` và lưu kết quả ở folder `faiss_store_with_taidng-UIT-ViQuAD2.0`. Trong này có file `id_map.json` là toàn bộ index của db (hơn 4k data)
- File thứ hai sẽ build faiss db từ tập `val`, tập `taidng/UIT-ViQuAD2.0` và 1 phần của tập `tdtunlp/wikipedia_vi` và lưu kết quả ở folder `faiss_store_with_taidng-UIT-ViQuAD2.0_tdtunlp-wikipedia_vi`. Trong này có file `id_map.json` là toàn bộ index của db (hơn 128k data)

### 2.2 Search + Hỏi đáp
Sử dụng threshold 0.6 làm ngưỡng để chọn những đoạn văn tương đồng (cosine similarity > 0.6).
Với hỏi đáp, với những câu hỏi không có đoạn văn nào thỏa mãn điều kiện trên, giữ nguyên kết quả inference. Với những câu hỏi có nhiều đoạn văn thỏa mãn, chỉ chọn đoạn văn có similarity cao nhất và đưa vào prompt

## 3. Flow phase2
**Các file inference**: `flow_phase2_{public|private}_test.py`.

Flow này sẽ evaluate lại kết quả running của Flow hỏi đáp cơ bản. Đầu vào gồm câu hỏi, lựa chọn và suy luận từ flow hỏi đáp cơ bản, yêu cầu model suy luận lại là đưa ra kết quả cuối cùng.


## 4. Flow hỏi đáp với prompt optimization
**Các file inference**: `flow_with_combine_prompt_{public|private}_test.py`.

Tương tự như flow hỏi đáp cơ bản nhưng prompt khác. Prompt này có nhiều instruction chi tiết hơn.
Cách làm:
- Từ tập public test, chọn ra những câu trả lời sai của flow hỏi đáp cơ bản (tầm 10-13 câu).
- Hỏi LLM vì sao những case này lại sai, yêu cầu chỉ ra nguyên nhân và viết lại prompt.
- Tổng hợp lại các prompt, yêu cầu LLM viết lại prompt duy nhất cuối cùng dựa vào những prompt đã sửa.

Xem các file `combine_better_prompts.py`, folder `combine_prompts` và folder `refine_prompts` (folder này gồm những prompt tinh chỉnh lại từ những ví dụ sai). File `better_prompts.json` lưu những prompt đã tinh chỉnh đó.

## 5. Ensemble kết quả
Từ 5 file kết quả trong folder `logging/results_private_test`:
- `private_test_result_LLM small.jsonl`
- `private_test_result_phase2_LLM small.jsonl`
- `private_test_result_retrieval2_LLM small.jsonl`
- `private_test_result_retrieval_LLM small.jsonl`
- `private_test_result_with_combine_prompt_LLM small.jsonl`

Chạy `submit_ensemble_private_test.py` để ensemble kết quả.

Thuật toán:
- Lựa chọn các kết quả được voting nhiều nhất (majority voting), Mục tiêu: Stablize result !
- Với những kết quả có số lượng voting ngang nhau, ưu tiên theo thứ tự các phần 1 2 3 4. Lý do đặt thứ tự như này là để cho phù hợp với thứ tự public test leaderboard của đội chơi !



# II. Installation & Inference

## 1. Installation

Các file `faiss_store_with_taidng-UIT-ViQuAD2.0/index.faiss`, `faiss_store_with_taidng-UIT-ViQuAD2.0_tdtunlp-wikipedia_vi/index.faiss`, `create_knowledge_embedding/data_rag_emb_tdtunlp-wikipedia_vi.jsonl`, `create_knowledge_embedding/data_rag_emb_tdtunlp-wikipedia_vi2.jsonl`, `crawl_knowledge_data/tdtunlp-wikipedia_vi.csv`, `crawl_knowledge_data/taidng-UIT-ViQuAD2.0.csv` đều cần download ở Link: https://drive.google.com/drive/folders/1MLDlzh2OJsTB6MSJ2A269HaMX2GWxluJ?usp=sharing (Do file size lớn, không upload lên GitHub được)

Ở ngoài folder, build docker image:
```
sudo docker build -t engineers_submission .
```

## 2. Inference 
Chạy lệnh docker run sau
```
sudo docker run --gpus all -v $(pwd)/data:/code/AInicorns_TheBuilder_public_v1.1/data -v $(pwd)/logging/results_private_test:/code/results_private_test -v $(pwd)/logging/submission_private_test:/code/submission_private_test -v $(pwd)/logging/create_data_embedding:/code/create_data_embedding -v $(pwd)/logging/retrieval_private_test:/code/retrieval_private_test -v $(pwd)/api-keys.json:/code/api-keys.json engineers_submission:latest
```
Chú ý phải mount `-v $(pwd)/api-keys.json:/code/api-keys.json` để mount `api-keys.json` vào trong foder code. Có thể thay api key của cuộc thi cho tập private test !

Ở đây file `private_test.json` được để trong folder `data` bên ngoài.
Một số các kết quả trung gian được lưu ở folder `logging` và các folder con của nó.
Sau khi chạy xong, file kết quả sẽ được lưu ở `logging/submission_private_test/submission.csv`.

Nếu chạy thành công hoàn toàn, thư mục `logging` ở ngoài phải có cấu trúc như sau:
```
tree ./logging

.
├── create_data_embedding
│   └── emb_private_test.jsonl
├── results_private_test
│   ├── private_test_result_LLM small.jsonl
│   ├── private_test_result_phase2_LLM small.jsonl
│   ├── private_test_result_retrieval2_LLM small.jsonl
│   ├── private_test_result_retrieval_LLM small.jsonl
│   └── private_test_result_with_combine_prompt_LLM small.jsonl
├── retrieval_private_test
│   ├── retrieval2_private_test.jsonl
│   └── retrieval_private_test.jsonl
└── submission_private_test
    └── submission.csv # <----------------- File cuối cùng cần nộp
```

# III. Lưu ý
- Các file dump ra ở thư mục logging cần có số dòng bằng với số sample của `private_test.json`. Ví có thể xảy ra trường hợp call API lỗi, gián đoạn, timeout, ... Nếu bị trường hợp này, tốt nhất cần chạy lại.
- Các model sử dụng chỉ gồm LLM small và LLM embeddings. Không bao gồm LLM large do trong quá trình thử nghiệm, đội chơi quan sát được accuracy bị giảm mạnh khi sử dụng LLM large.
- Các file `flow_...` được thiết kết để dump ra các file JSONL. Khi chạy lại các file `flow_...` nhiều lần thì sẽ không bị call lại API request. Điều này có tác dụng tận dụng tối đa API quota limit của cuộc thi, tránh việc 1 API lỗi ảnh hưởng tới toàn bộ quá trình. Đây cũng là lý do JSONL được đội chơi sử dụng, thay vì file JSON thông thường.
- File `norm_jsonl.py` để chuẩn hóa, sắp xếp lại các file JSONL cho chuẩn chỉ.
- **Các file, folder thực sự cần thiết cho quá trình inference đội chơi đã lưu kỹ ở file `inference.sh`**.
- **Nếu có liên hệ thắc mắc, chạy code trục trặc vui lòng liên hệ tác giả Đào Nguyên Dương ở email: nguyenduongyht@gmail.com, telegram: @duongkstn hoặc tạo issue trên GitHub repos này**




Đội chơi chưa thể generate ra file `submission_time.csv` ở Docker, tuy nhiên đã add vào code github (`submit_time.py`). Nguyên nhân:
- BTC Update document mà không thông báo gì, đội chơi mới biết tin lúc 0h ngày 20 tháng 12.
- Docker đội chơi đã đóng và đưa lên Docker Hub, và trong sáng thứ 7 ngày 20 tháng 12 không thể code thêm phần `submission_time.csv` ngay lập tức (Do điều kiện máy móc ở nhà không đủ để build Docker).

Mong BTC thông cảm và bỏ qua!
