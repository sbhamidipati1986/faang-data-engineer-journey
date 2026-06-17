from transformers import AutoTokenizer

text="I am testing tokens"
model_name="gpt2"

tokenizer= AutoTokenizer.from_pretrained(model_name)
tokens=tokenizer.tokenize(text)
encoded_tokens=tokenizer.encode(text)
print(tokens,encoded_tokens)
print(tokenizer.decode(encoded_tokens))
