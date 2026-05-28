from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=200,
    pad_token_id=50256
)

def get_retriever(vectorstore, k=3):
    return vectorstore.as_retriever(search_kwargs={"k": k})

def answer_question(question, retriever):
    docs = retriever.invoke(question)
    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""You are an expert on ancient Indian knowledge and the Vedas.
Use the context below to answer the question.

Context:
{context}

Question: {question}

Answer:"""

    result = generator(prompt)[0]["generated_text"]
    answer = result.split("Answer:")[-1].strip()
    return answer, docs