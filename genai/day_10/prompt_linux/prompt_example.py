import os
os.environ["HF_TOKEN"]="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"

from transformers import pipeline

generator = pipeline(
    "text-generation",
    model= "Qwen/Qwen2.5-1.5B-Instruct"
)
s1=''
with open("/home/surya/faang/genai/day_10/prompt_linux/pipeline_error.log",'r') as f:
	for line in f:
		s1+=line

prompt= """
You are a senior Azure Data Engineer.

Task:
Analyze this pipeline log and identify the root cause.

Log:
"""+s1+"""

Output format:
Root Cause:
Evidence:
Immediate Fix:
Prevention:
"""	

result = generator(
    prompt,
    max_new_tokens=150,
    do_sample=True,
    temperature=0.7,
    pad_token_id=50256
)

print(result[0]["generated_text"])
