from  llm_utils import local_llm
system_str='''
You are an expert SQL trainer.
Use ANSI SQL.
Rules
- Use ANSI SQL.
- 
- no documentation
- no explaination
- No Assistant message
- Do not plan steps
- Do not add assistant in output
- Do not add extra words
'''
human_str="""
Generate SQL for the following requirement.
Question: {question}
Rules:
- Return one SQL query only
- Do not use MySQL-specific functions
- Do not use markdown
"""

llm=local_llm.llm_pipeline(tokens=300)
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm
print(prompt)
output=llm_chain.invoke({'question':'Check orders placed in last 30 days?'})
print(output)
