import os
import json

if __name__ == "__main__":
    f2 = open("data_rag_emb_tdtunlp-wikipedia_vi2.jsonl", 'a')
    with open("data_rag_emb_tdtunlp-wikipedia_vi.jsonl", 'r') as f:
        dem = 0
        ok_lines = []
        for line in f.readlines():
            # print('>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')
            orig_line = line.strip()
            line = orig_line

            if line == "":
                continue
            try:
                line = json.loads(line)
            except:
                assert line[-1] == "}", line
                try:
                    line = json.loads(line[line.find('"emb": ') + len('"emb": '):-1])
                    assert len(line) == 1024
                    line = {"emb": line}
                except:
                    line = None
                
                

            if line != None and line["emb"] != None:
                assert len(line["emb"]) == 1024
                # jsonl_emb_data.append(line["emb"])
                # ids.append(f"tdtunlp-wikipedia_vi_{dem}")
                dem += 1
                info = {
                    "text": line["question"],
                    "emb": line["emb"]
                }
                f2.write(json.dumps(info, ensure_ascii=False) + "\n")