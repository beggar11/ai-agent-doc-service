from openai import OpenAI
from app.core.config import OPENAI_API_KEY, OPENAI_BASE_URL, LLM_MODEL

client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)


def generate_document(topic: str, format: str = "markdown") -> dict:
    system_prompt = (
        "你是一个专业的技术文档撰写助手。请根据用户提供的主题，生成高质量的技术文档。\n"
        "文档应该结构清晰、内容详实、易于理解。"
    )

    if format == "markdown":
        system_prompt += "\n请使用 Markdown 格式，包含标题层级、代码块、列表等格式要素。"

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"请为我撰写一份关于「{topic}」的技术文档。"},
        ],
        temperature=0.7,
    )

    content = response.choices[0].message.content
    # Generate a title from topic
    title = topic.strip()[:100]

    return {"title": title, "content": content, "format": format}
