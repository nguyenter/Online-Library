from __future__ import annotations

from flask import Blueprint, render_template, request

from app.utils import build_home_context


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
def admin_home():
    category = request.args.get("category")
    return render_template("admin/index", **build_home_context(category=category))
