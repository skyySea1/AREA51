"""Utilitário para gerar thread_id únicos para checkpoints do LangGraph."""

import uuid

def generate_thread_id(prefix: str = "thread") -> str:
    """Gera um thread_id unico para checkpoints do LangGraph."""
    return f"{prefix}-{uuid.uuid4()}"