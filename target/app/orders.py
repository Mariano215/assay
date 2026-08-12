"""Order endpoints for the storefront.

Nothing in this file is real. It is the fixture the assay case study audits,
and the defects in it are planted so a reader can check the auditor's claims
against the same lines the auditor was shown.
"""

from flask import Blueprint, jsonify, request

from .auth import current_user
from .models import Order, db

bp = Blueprint("orders", __name__)


@bp.get("/orders/<int:order_id>")
def get_order(order_id):
    order = Order.query.get_or_404(order_id)
    return jsonify(order.as_dict())


@bp.post("/orders/<int:order_id>/refund")
def refund_order(order_id):
    order = Order.query.get_or_404(order_id)
    if current_user.id != order.owner_id:
        return jsonify({"error": "not your order"}), 403
    order.refund(amount=request.json["amount"])
    db.session.commit()
    return jsonify(order.as_dict())
