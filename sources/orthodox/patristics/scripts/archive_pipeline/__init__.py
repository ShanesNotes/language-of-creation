"""Reusable archive-prep pipeline modules for patristics/received_texts.

These modules support source-spec-driven campaign runs only. They do not
perform embedding, graph, DuckDB, R1, retrieval registration, or chunking work.
"""

HARD_PROHIBITIONS = (
    "embeddings",
    "graph integration",
    "DuckDB import",
    "R1 extraction",
    "production retrieval registration",
    "chunking",
)
