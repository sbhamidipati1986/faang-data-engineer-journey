import os
os.environ["HF_TOKEN"]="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"
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
base_path='/home/surya/faang/genai/ai_data_migration_assistant/knowledge_base/'
vectordb_path="/home/surya/faang/genai/ai_data_migration_assistant/vectordb/"
collection_name = "migration_knowledge_base"
sub_folders=os.listdir(base_path)
md_files=[]
em=HuggingFaceEmbeddings(model_name='BAAI/bge-small-en-v1.5')
chroma=Chroma(collection_name=collection_name,embedding_function=em,persist_directory=vectordb_path)
for i in sub_folders:
	for path,dir,files in os.walk(f"{base_path}{i}"):
		md_files.extend([f"{path}/{file}"for file in files if file.endswith('.md')])

for i in  md_files:
	file=TextLoader(i).load()
	splitter=RecursiveCharacterTextSplitter(chunk_size=300,separators=['\n\n\n\n','\n\n','\n\n\n',"\n\n", "\n", ". ", " ", ""],chunk_overlap=30)
	docs=splitter.split_documents(file)
	chroma.add_documents(docs)

