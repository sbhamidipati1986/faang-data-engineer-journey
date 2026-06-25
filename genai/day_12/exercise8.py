from  llm_utils import local_llm
system_str='''
You are a Databricks expert


Rules:
- Do not generate SQL or code.
- Do not add introduction.
- Do not add conclusion.
- Return only the requested sections.
- Be technically accurate.
- Do not include Assistant label in output
'''
human_str="""
Explain how to optimize the following Spark job:

{job}

Return exactly in this format:
- Do not include pyspark code in output
Issues:
- ...

Optimizations:
- ...

Expected Improvements:
- ...

"""

llm=local_llm.llm_pipeline(tokens=500)
prompt=local_llm.chatprompt(system_str,human_str)
llm_chain= prompt|llm

output=llm_chain.invoke({'job':
'''PySpark job reads 500 GB sales data from ADLS in Parquet format, 
joins it with a small product dimension table, performs groupBy on customer_id and product_category, 
and writes output to Delta Lake. 
The job is taking 2 hours and has shuffle spill, skewed tasks, and too many small output files.'''
})
print(output)
