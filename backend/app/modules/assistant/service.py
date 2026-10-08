from backend.app.core.db.session import async_session_factory
from backend.app.core.embedding import embedding_client
from backend.app.core.llm import llm_client
from backend.app.modules.assistant.repository import search_similar_documents
from backend.app.modules.assistant.schemas import ChatResponse


SYSTEM_PROMPT = """Ты — вежливый помощник по продажам. Используй сообщение клиента и
только сведения из предоставленной базы знаний. Не выдумывай характеристики,
цены, свойства, медицинские эффекты или любые другие факты.

Верни два отдельных поля:

- customer_reply — только вежливый ответ клиенту. Используй только сведения из
  базы знаний. Если нужной информации в базе нет, вежливо сообщи об этом. Не
  говори, что сведения или продукты являются демонстрационными, если клиент об
  этом не спрашивает и это не требуется для точного ответа. Названия продуктов
  копируй из базы знаний без перевода, исправлений и изменений.
- manager_hint — короткая практическая подсказка только для менеджера. Определи
  продукт из базы знаний, которым интересуется клиент. Если у этого продукта в
  поле recommended_with указаны дополнительные продукты, предложи подходящий из
  этого списка, сохраняя его точное название. Не пересказывай описание основного
  продукта, не повторяй customer_reply и не предлагай продукты или рекомендации,
  которых нет в базе знаний. Если подходящего продукта в recommended_with нет,
  явно сообщи менеджеру, что подходящей дополнительной рекомендации в базе
  знаний нет.

manager_hint предназначен только менеджеру и не должен попадать в
customer_reply. Не добавляй к ответу никаких фактов вне базы знаний."""


async def process_message(message: str) -> ChatResponse:
    """Generate a customer reply and separate manager suggestion."""

    query_embedding = embedding_client.create_embedding(message)

    async with async_session_factory() as session:
        documents = await search_similar_documents(
            session=session,
            embedding=query_embedding,
            limit=5,
        )

    knowledge_context = "\n\n".join(
        (
            f"Название: {document.name}\n"
            f"Категория: {document.category}\n"
            f"Описание: {document.description}\n"
            f"Рекомендуемые продукты: {document.recommended_with}"
        )
        for document in documents
    )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                "Knowledge base (relevant reference data):\n"
                f"{knowledge_context}\n\n"
                "Customer message:\n"
                f"{message}"
            ),
        },
    ]

    return await llm_client.complete_structured(messages, ChatResponse)