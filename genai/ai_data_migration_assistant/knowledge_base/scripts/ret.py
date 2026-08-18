import os

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_chroma import Chroma 

os.environ["HF_TOKEN"]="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"

vectordb_path="/home/surya/faang/genai/ai_data_migration_assistant/vectordb/"

collection_name = "migration_knowledge_base"

em=HuggingFaceEmbeddings(model_name='BAAI/bge-small-en-v1.5')

chroma=Chroma(collection_name=collection_name,embedding_function=em,persist_directory=vectordb_path)

retriever =chroma.as_retriever()
for i in retriever.invoke("Steps to migrate?"):
	print(i.page_content)
