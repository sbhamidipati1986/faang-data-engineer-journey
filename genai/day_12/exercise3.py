from  llm_utils import local_llm
system_str='''
You are a data engineering trainer.

Rules:
- Maximum 5 points
- Beginner friendly
- One real-world example
'''
human_str="Explain {topic}"

llm=local_llm.llm_pipeline()
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm
output=llm_chain.invoke({'topic':'What is NOSQL?'})
print(output)
