from transformers import AutoTokenizer, AutoConfig

model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
config = AutoConfig.from_pretrained(model_name)

print("Model:", model_name)
print("Context window / max positions:", config.n_positions)
print("Tokenizer max length:", tokenizer.model_max_length)

text = "Data Engineering " * 1000

token_ids = tokenizer.encode(text)

print("\nInput text word count:")
print(len(text.split()))

print("\nInput token count:")
print(len(token_ids))

if len(token_ids) > config.n_positions:
    print("\nResult: Input is bigger than model context window")
    print("Action needed: chunking, summarization, or retrieval")
else:
    print("\nResult: Input fits inside model context window")
