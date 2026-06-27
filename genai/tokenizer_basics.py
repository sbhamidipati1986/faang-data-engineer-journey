from transformers import pipeline,AutoTokenizer
model_name = "Qwen/Qwen2.5-1.5B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_name)
texts = [
    "I love data engineering.",
    "HTTP 429 Too Many Requests",
    "ADF pipeline failed at 2 AM.",
    "Databricks job completed successfully.",
    "Tokenization is not always equal to word splitting."
]

for text in texts:
	tokens=tokenizer.tokenize(text)
	token_ids=tokenizer.encode(tokens)
	decoded_text=tokenizer.decode(token_ids)
	
	print("=" * 80)
	print("Original Text:")
	print(text)
	print("\nTokens:")
	print(tokens)
	print("\nToken IDs:")
	print(token_ids)
	print("\nToken Count:")
	print(len(token_ids))
	print("\nDecoded Text:")
	print(decoded_text)
