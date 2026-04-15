from __future__ import annotations

from flask import Blueprint, abort, render_template, request

from app.models import get_book_by_id
from app.utils import build_home_context


index_bp = Blueprint("index", __name__)


@index_bp.route("/")
def home():
    category = request.args.get("category")
    return render_template("admin/index", **build_home_context(category=category))


@index_bp.route("/books/<int:book_id>")
def book_detail(book_id: int):
    book = get_book_by_id(book_id)
    if book is None:
        abort(404)
    return render_template("admin/book_detail.html", book=book)
