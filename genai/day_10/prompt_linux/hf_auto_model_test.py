import os

os.environ["HF_TOKEN"]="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"

from transformers import pipeline,AutoTokenizer,AutoModel,AutoModelForCausalLM

checkpoint="Qwen/Qwen2.5-1.5B-Instruct"
tokenizer=AutoTokenizer.from_pretrained(checkpoint)
model=AutoModelForCausalLM.from_pretrained(checkpoint)
tokens=tokenizer.tokenize("What Am I doing?")
encoded_tokens=tokenizer.encode(tokens)
print(encoded_tokens)
pipe=pipeline("text-generation",model=checkpoint,tokenizer=tokenizer)
print(pipe("What Am I doing?"))
