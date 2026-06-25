from transformers import AutoTokenizer 
model_name = "Qwen/Qwen2.5-1.5B-Instruct" 
tokenizer = AutoTokenizer.from_pretrained(model_name) 
texts = [ "I love data engineering.", "HTTP 429 Too Many Requests", "ADF pipeline failed at 2 AM.", "Databricks job completed successfully." ] 
for text in texts: 
	tokens = tokenizer.tokenize(text) 
	token_ids = tokenizer.encode(text) 
	print("=" * 80) 
	print("Text:") 
	print(text) 
	print("\nTokens:") 
	print(tokens) 
	print("\nToken IDs:") 
	print(token_ids) 
	print("\nToken count:") 
	print(len(token_ids)) 
	print("\nDecoded:") 
	print(tokenizer.decode(token_ids))
