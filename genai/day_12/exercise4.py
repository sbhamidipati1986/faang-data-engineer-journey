from  llm_utils import local_llm
system_str='''
You are an interviewer.
Rules:
- Ask exactly 5 questions.
- Do not provide answers.
- Do not add introduction.
- Do not add conclusion.
- Do not add sub questions.
'''
human_str="""
Ask exactly 5 interview questions about {topic}.
Return only:
1.
2.
3.
4.
5.
"""

llm=local_llm.llm_pipeline()
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm
output=llm_chain.invoke({'topic':'What is SPARK?'})
print(output)
