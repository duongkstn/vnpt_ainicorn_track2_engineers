import os
import json
import pandas as pd
from tqdm import tqdm
from datasets import load_dataset
from unicodedata import normalize

# dataset = load_dataset("tdtunlp/wikipedia_vi", split='train', cache_dir="cache_dir")
# print(dataset)
# df = dataset.to_pandas()
# df.fillna("", inplace=True)
# print(df, type(df))
# df = df[['text']]
# def clean(x):
#     x = normalize("NFC", x)
#     x = x.strip()
#     return x
# df['text'] = df['text'].apply(lambda x: clean(x))
# df.drop_duplicates(inplace=True)
# df = df[df['text'] != ""]
# df.to_csv("tdtunlp-wikipedia_vi.csv", index=False)


dataset = load_dataset("taidng/UIT-ViQuAD2.0", split='train', cache_dir="cache_dir")
print(dataset)
df = dataset.to_pandas()
df.fillna("", inplace=True)
print(df, type(df))

df = df[['context']]
df.rename(columns={"context": "text"}, inplace=True)
def clean(x):
    x = normalize("NFC", x)
    x = x.strip()
    return x
df['text'] = df['text'].apply(lambda x: clean(x))
df.drop_duplicates(inplace=True)
df = df[df['text'] != ""]
df.to_csv("taidng-UIT-ViQuAD2.0.csv", index=False)

