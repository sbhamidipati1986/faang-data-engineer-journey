from  llm_utils import local_llm
system_str='''
Write a complete Python 3 function for:

Rules:
- Return only executable Python 3 code.
- No markdown.
- No explanation.
- No doc string.
- No Assistant label.
'''
human_str="""Write Python code for: {problem}
format:
def func_name:
	...
	return list
	"""

llm=local_llm.llm_pipeline(tokens=300)
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm
output=llm_chain.invoke({'problem':'solve 3sum leetcode?'})
print(output)
