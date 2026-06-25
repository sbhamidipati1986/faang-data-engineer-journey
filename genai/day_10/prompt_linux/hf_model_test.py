import os

os.environ["HF_TOKEN"]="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"
from transformers import pipeline

model="Qwen/Qwen2.5-1.5B-Instruct"
pipe=pipeline("text-generation",model=model)

print(pipe("Tell me what am I doing?"))
