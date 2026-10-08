from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.modules.assistant.models.knowledge import KnowledgeDocument


async def search_similar_documents(
    session: AsyncSession,
    embedding: list[float],
    limit: int = 5,
) -> list[KnowledgeDocument]:
    """Return knowledge documents most similar to the given embedding."""

    statement = (
        select(KnowledgeDocument)
        .where(KnowledgeDocument.embedding.is_not(None))
        .order_by(
            KnowledgeDocument.embedding.cosine_distance(embedding)
        )
        .limit(limit)
    )

    result = await session.execute(statement)

    return list(result.scalars().all())
