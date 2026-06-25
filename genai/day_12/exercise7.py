from  llm_utils import local_llm
system_str='''
You are azure data engineer.
Rules
- no documentation
- no explaination
- No Assistant message
- Do not plan steps
- Do not add assistant in output
- Do not add extra words
'''
human_str="""
Design an ADF pipeline for {topic}

Include:
- Activities
- Error handling
- Monitoring

"""

llm=local_llm.llm_pipeline(tokens=300)
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm
output=llm_chain.invoke({'topic':'Move onprem SQl to ADLS gen2'})
print(output)
