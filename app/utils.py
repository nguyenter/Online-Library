from __future__ import annotations


def build_home_context(category: str | None = None):
    from app.models import get_library_stats, get_recent_books

    return {
        "stats": get_library_stats(),
        "books": get_recent_books(category=category),
        "selected_category": category,
    }
