from openai import OpenAI
from app.core.config import OPENAI_API_KEY, OPENAI_BASE_URL, LLM_MODEL
from app.vector_store.chroma_store import search_similar

client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)


def rag_ask(question: str, top_k: int = 5) -> dict:
    # Vector search for relevant chunks
    chunks = search_similar(question, top_k=top_k)

    if not chunks:
        return {
            "answer": "没有找到相关文档来回答这个问题。",
            "sources": [],
        }

    # Build context from retrieved chunks
    context_parts = []
    sources = []
    for chunk in chunks:
        context_parts.append(f"【文档{chunk['doc_id']}】\n{chunk['content']}")
        sources.append({"doc_id": chunk["doc_id"], "content": chunk["content"][:200]})

    context = "\n\n".join(context_parts)

    system_prompt = (
        "你是一个基于文档的智能助手。请根据提供的文档内容回答用户的问题。\n"
        "如果文档内容不足以回答问题，请如实告知，不要编造信息。\n"
        "回答时请尽量引用文档中的具体信息。"
    )

    user_prompt = f"参考文档：\n{context}\n\n问题：{question}\n\n请基于文档内容回答："

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,
    )

    answer = response.choices[0].message.content
    return {"answer": answer, "sources": sources}
