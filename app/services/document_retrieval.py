"""Role-protected document retrieval."""

import psycopg

from app.config import get_settings
from app.models.schemas import AskResponse, Citation


def retrieve_answer(question: str, role: str) -> AskResponse:
    """Retrieve matching documents permitted for the user's role."""
    fallback = AskResponse(
        answer="I don't know. No authorized sources support this answer.",
        citations=[],
    )

    if role not in {"reader", "admin"}:
        return fallback

    settings = get_settings()

    with psycopg.connect(
        host=settings.postgres_host,
        port=settings.postgres_port,
        dbname=settings.postgres_db,
        user=settings.postgres_user,
        password=settings.postgres_password.get_secret_value(),
        connect_timeout=3,
        options="-c statement_timeout=5000",
    ) as conn:
        rows = conn.execute(
            """
            SELECT source, body
            FROM documents
            WHERE %s = ANY(allowed_roles)
              AND to_tsvector('english', body)
                  @@ plainto_tsquery('english', %s)
            ORDER BY id
            LIMIT 3
            """,
            (role, question),
        ).fetchall()

    if not rows:
        return fallback

    return AskResponse(
        answer=rows[0][1],
        citations=[Citation(source=source, passage=body) for source, body in rows],
    )
