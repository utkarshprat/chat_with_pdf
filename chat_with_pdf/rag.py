from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_core.prompts import PromptTemplate

def build_rag(chunks):
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    vectorstore = FAISS.from_documents(chunks, embeddings)
    retriever = vectorstore.as_retriever()

    llm = OllamaLLM(
        model="mistral",
        temperature=0
    )

    prompt = PromptTemplate(
        template="""
You must answer ONLY using the context below.
If the answer is not in the context, reply exactly:
"Answer not found in the document."

Context:
{context}

Question:
{question}

Answer:
""",
        input_variables=["context", "question"]
    )

    def qa(question: str):
        docs = retriever.invoke(question)
        context = "\n\n".join(d.page_content for d in docs)

        return llm.invoke(
            prompt.format(
                context=context,
                question=question
            )
        )

    return qa
