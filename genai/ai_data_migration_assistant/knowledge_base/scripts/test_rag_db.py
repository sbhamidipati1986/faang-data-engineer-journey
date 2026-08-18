import sys

sys.path.append("/home/surya/faang/genai/day_12")
from langchain_huggingface import HuggingFaceEmbeddings
from llm_utils.local_llm import *
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
os.environ["OPENAI_API_KEY"]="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"
base_path='/home/surya/faang/genai/ai_data_migration_assistant/knowledge_base/'
vectordb_path="/home/surya/faang/genai/ai_data_migration_assistant/vectordb/"
collection_name = "migration_knowledge_base"
sub_folders=os.listdir(base_path)
md_files=[]
em=HuggingFaceEmbeddings(model_name='BAAI/bge-small-en-v1.5')
chroma=Chroma(collection_name=collection_name,embedding_function=em,persist_directory=vectordb_path)
retriever=chroma.as_retriever(search_kwargs={"k": 3})
model_id = "Qwen/Qwen2.5-1.5B-Instruct"
llm=ChatOpenAI(model='gpt-4o-mini',temperature=0)
query="How do I migrate SQL Server identity columns to PostgreSQL?"
docs = chroma.similarity_search(query, k=6)
#for doc in docs:
    #print("SOURCE:", doc.metadata["source"])
    #print(doc.page_content[:500])
    #print("-" * 80)


system = """
You are a strict RAG answer generator.

Rules:
- Use only the context.
- Do not add any external details.
- Do not mention files, rollback, indexes, tools, or scripts unless present in context.
- Copy the mapping exactly from context.
- Keep answer under 120 words.

Context:
{context}
"""

human = """
Question:
{question}

Answer format:
- Direct answer
- Key mapping
- Validation points
- Source files used
"""

prompt=chatprompt(system,human)

docs = retriever.invoke(query)

context = "\n\n".join([
    f"Source: {doc.metadata['source']}\n{doc.page_content}"
    for doc in docs
])

chain = prompt | llm

response = chain.invoke({
    "context": context,
    "question": query
})

print(response.content)
