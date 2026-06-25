import os
os.environ["HF_TOKEN"]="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"
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate
from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline

def llm_pipeline(checkpoint='Qwen/Qwen2.5-1.5B-Instruct',tokens=120):
	pipe=pipeline(model=checkpoint,max_new_tokens=tokens,do_sample=False,return_full_text=False)
	return HuggingFacePipeline(pipeline=pipe)

def chatprompt(systemrole,humanrole):
	template=ChatPromptTemplate.from_messages([('system',systemrole),('human',humanrole)])
	return template

def prompt(template):
	prompt = PromptTemplate.from_template(template)
	return prompt
