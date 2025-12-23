from flask import Blueprint, request, jsonify
from app.models.comment import Comment
from app import db

comment_bp = Blueprint("comments", __name__)

# CREATE
@comment_bp.route("/comments", methods=["POST"])
def add_comment():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON body required"}), 400

    if "task_id" not in data or "content" not in data:
        return jsonify({"error": "task_id and content are required"}), 400

    comment = Comment(
        task_id=data["task_id"],
        content=data["content"]
    )
    db.session.add(comment)
    db.session.commit()

    return jsonify({
        "id": comment.id,
        "message": "Comment added"
    }), 201


# READ ALL
@comment_bp.route("/comments", methods=["GET"])
def get_all_comments():
    comments = Comment.query.all()
    return jsonify([
        {
            "id": c.id,
            "task_id": c.task_id,
            "content": c.content
        } for c in comments
    ]), 200


# READ ONE
@comment_bp.route("/comments/<int:id>", methods=["GET"])
def get_single_comment(id):
    comment = Comment.query.get(id)

    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    return jsonify({
        "id": comment.id,
        "task_id": comment.task_id,
        "content": comment.content
    }), 200


# UPDATE
@comment_bp.route("/comments/<int:id>", methods=["PUT"])
def update_comment(id):
    comment = Comment.query.get(id)

    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    data = request.get_json()

    if "content" not in data:
        return jsonify({"error": "content required"}), 400

    comment.content = data["content"]
    db.session.commit()

    return jsonify({"message": "Comment updated"}), 200


# DELETE
@comment_bp.route("/comments/<int:id>", methods=["DELETE"])
def delete_comment(id):
    comment = Comment.query.get(id)

    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    db.session.delete(comment)
    db.session.commit()

    return jsonify({"message": "Comment deleted"}), 200
