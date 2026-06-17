from transformers import AutoTokenizer

model_name = "gpt2"
tokenizer = AutoTokenizer.from_pretrained(model_name)

texts = [
    "Data Engineering",
    "customer_id",
    "Internationalization",
    "2026-06-17",
    "ERROR Database connection failed",
    "I love SQL."
]

for text in texts:
    tokens = tokenizer.tokenize(text)
    token_ids = tokenizer.encode(text)

    print("=" * 60)
    print("Text:")
    print(text)

    print("\nTokens:")
    print(tokens)

    print("\nToken IDs:")
    print(token_ids)

    print("\nToken count:")
    print(len(token_ids))

    print("\nToken to ID mapping:")
    for token, token_id in zip(tokens, token_ids):
        print(token, "->", token_id)

    print("\nDecoded text:")
    print(tokenizer.decode(token_ids))
