import os
os.environ["HF_TOKEN"]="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"
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import HuggingFacePipeline 
from transformers import pipeline
prompt= PromptTemplate.from_template("What is the role of {question} in 3 points")
checkpoint='Qwen/Qwen2.5-1.5B-Instruct'
pipe=pipeline('text-generation',model=checkpoint)
result=prompt.invoke({'question':'Delta lake'})
llm=HuggingFacePipeline(pipeline=pipe)
output=llm.invoke(result.text)
print(output)
