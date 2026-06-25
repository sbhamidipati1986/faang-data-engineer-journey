import os
os.environ["HF_TOKEN"]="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"
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline
str='''You are a SQL expert.

Task:
Generate a SQL query for the given requirement.

Rules:
- Return only SQL.
- No explanation.
- No markdown.'''

prompt=ChatPromptTemplate.from_messages([
('system',str),
('human','provide sql query for {question}')])

pipe=pipeline('text-generation',model='Qwen/Qwen2.5-1.5B-Instruct',do_sample=False,return_full_text=False,temperature=0.3)
llm=HuggingFacePipeline(pipeline=pipe)
llm_chain=prompt|llm
output=llm_chain.invoke({'question':'Second highest salary'})
print(output)
