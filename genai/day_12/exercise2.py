import os
os.environ["HF_TOKEN"]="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"
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline
system_pr='''
You are a production support engineer.

Return:
- Root Cause
- Immediate Fix
- Prevention
'''
human_pr='''
Analyze the following log:

{log}
'''

with open('/home/surya/faang/linux/day_6/app.log','r') as f:
	log=f.read()

print(type(log))

prompt=ChatPromptTemplate.from_messages([('system',system_pr),('human',human_pr)])
pipe=pipeline('text-generation',model='Qwen/Qwen2.5-1.5B-Instruct',do_sample=False,temperature=0.3,return_full_text=False)
hmodel=HuggingFacePipeline(pipeline=pipe)
llm=prompt|hmodel
output=llm.invoke({'log':log})
print(output)
