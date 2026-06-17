from transformers import AutoTokenizer

text = "I am testing tokens"
model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)

tokens = tokenizer.tokenize(text)
encoded_tokens = tokenizer.encode(text)

print("Text:")
print(text)

print("\nTokens:")
print(tokens)

print("\nToken IDs:")
print(encoded_tokens)

print("\nToken count:")
print(len(encoded_tokens))

print("\nToken to ID mapping:")
for token, token_id in zip(tokens, encoded_tokens):
    print(token, "->", token_id)

print("\nDecoded text:")
print(tokenizer.decode(encoded_tokens))
