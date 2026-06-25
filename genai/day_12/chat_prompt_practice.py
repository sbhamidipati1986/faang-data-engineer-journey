import os
os.environ["HF_TOKEN"]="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"
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline
prompt=ChatPromptTemplate.from_messages([('system','''You are data engineering trainer
Rules:
- Answer only the user's question.
- Do not ask follow-up questions.
- Do not continue the conversation.
- Stop after completing the answer.'''),
('human','''explain {topic} in 3 points with out any examples.
''')])
checkpoint='Qwen/Qwen2.5-1.5B-Instruct'
pipe=pipeline('text-generation',model=checkpoint,    do_sample=False,
    return_full_text=False)
llm=HuggingFacePipeline(pipeline=pipe)
llm_chain=prompt|llm
output=llm_chain.invoke({'topic':'Spark optimization'})
print(output)
