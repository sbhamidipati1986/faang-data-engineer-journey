from transformers import AutoModelForCausalLM
from transformers import pipeline,AutoTokenizer
model_name = "Qwen/Qwen2.5-1.5B-Instruct"
tokenizer=AutoTokenizer.from_pretrained(model_name)
model=AutoModelForCausalLM.from_pretrained(model_name)
texts = [
    "I love data engineering.",
    "HTTP 429 Too Many Requests",
    "ADF pipeline failed at 2 AM.",
    "Databricks job completed successfully.",
    "Tokenization is not always equal to word splitting."
]

for text in texts:
	tokens=tokenizer.tokenize(text)
	input=tokenizer(text, return_tensors="pt")
	output_id=model.generate(**input)
	print(tokenizer.decode(output_id[0]))
