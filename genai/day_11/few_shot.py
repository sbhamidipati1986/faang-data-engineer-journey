import os
os.environ["HF_TOKEN"]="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"
from transformers import pipeline
model='Qwen/Qwen2.5-1.5B-Instruct'

few_question = "What are spark optimization techniques?"
few_prompt = f"""
You are a data engineering trainer.

Answer only in the format shown below.

Example 1:
question:"What are the storage optimization techniques in delta lake?"
answer:"Partition,Z-order,Liquid clustering,optimize,Vacuum,deletion vectors"

Example 2:
question:"What is ACID full form?"
answer:"Atomicity,Consistency,Isolation,Durability"

question:"{few_question}"
answer:
"""
pipe=pipeline('text-generation',model=model)
result = pipe(
    few_prompt,
    do_sample=False,
    max_new_tokens=80,
    return_full_text=False
)

print(result[0]["generated_text"].strip())
