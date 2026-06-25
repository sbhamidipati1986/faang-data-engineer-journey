import os
os.environ["HF_TOKEN"]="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"

from transformers import pipeline
pipe=pipeline('text-generation',model="Qwen/Qwen2.5-1.5B-Instruct")
question="what is the difference between system prompt vs user prompt"
prompt=f"""
Role:You are a senior AI engineer. Please answer the below questions using json format. No extra outputs
	'question':{question}
	'answer':'Model answer'
"""
prompt = f"""
You are a senior AI engineer.

Return raw JSON only.
Do not use markdown.
Do not wrap output in ```json.
Do not add extra text.

Format:
{{
  "question": "{question}",
  "answer": ""
}}

Question:
{question}
"""
result=pipe(prompt,temperature=0.0,do_sample=False)
print(result[0]['generated_text'])
