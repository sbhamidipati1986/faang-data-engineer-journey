from  llm_utils import local_llm
system_str='''
You are a senior AI architect with expertise in Azure, Databricks, Spark, Python, SQL and Agentic AI.


Rules
- no documentation
- no explaination
- No Assistant message
- Do not plan steps
- Do not add assistant in output
- Do not add extra words
'''
human_str="""
Your job is to help data engineers prepare for FAANG interviews include technologies to be prepared.
{question}

"""
from langchain_core.runnables import RunnableLambda

clean = RunnableLambda(
    lambda x: x.split("Note:")[0]
              .replace("Assistant:", "")
              .strip()
)
llm=local_llm.llm_pipeline(tokens=200)
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm|clean
output=llm_chain.invoke({'question':'Prepare 30 day Faang company preparation plan for data engineer?'})
print(output)
