import os
os.environ["HF_TOKEN"]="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"

from utils.prompt_loader import load_prompt
from transformers import pipeline

pipe=pipeline('text-generation',model='Qwen/Qwen2.5-1.5B-Instruct')

prompt = load_prompt(
    "few_shot.txt",
    role="data engineering trainer",
    example_question_1="What are the storage optimization techniques in delta lake?",
    example_answer_1="Partition,Z-order,Liquid clustering,optimize,Vacuum,deletion vectors",
    example_question_2="What is ACID full form?",
    example_answer_2="Atomicity,Consistency,Isolation,Durability",
    question="What are Spark optimization techniques?"
)

print(prompt)
result = pipe(
    prompt,
    do_sample=False,
    max_new_tokens=250,
    return_full_text=True
)

print(result[0]["generated_text"].strip())
