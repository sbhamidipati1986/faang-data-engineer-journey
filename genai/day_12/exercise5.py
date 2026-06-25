from  llm_utils import local_llm
system_str='''
You are a prompt beautifier.

Rewrite the following prompt professionally.


Keep the meaning unchanged.

Rules:
- Identify role and instructions,rules
- No markdown.
- Do not provide any script
- Raw string that should be passed to LLM
- Do not add additional messages
'''
human_str="""prompt {topic}
format:
([
('system',''),('human','')
])

"""
system_str1 = """
You are an interviewer.

Rules:
- Return exactly 5 questions.
- Do not answer.
- Do not explain.
- Do not write Assistant:
- Stop after question 5.
"""

human_str1= """
Ask exactly 5 interview questions about {topic}.

Format:
1.
2.
3.
4.
5.
"""
llm=local_llm.llm_pipeline()
prompt=local_llm.chatprompt(system_str,human_str)
prompt1=local_llm.chatprompt(system_str1,human_str1)
llm_chain= prompt|llm|prompt1|llm
output=llm_chain.invoke({'topic':"explain_spark"})
print(output)
