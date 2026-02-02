from flask import Blueprint, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models import Comment, Post
from app.comments.forms import CommentForm

comments_bp = Blueprint("comments", __name__)

@comments_bp.route("/add/<int:post_id>", methods=["POST"])
@login_required
def add(post_id):
    form = CommentForm()
    if form.validate_on_submit():
        comment = Comment(
            content=form.content.data,
            author=current_user,
            post=Post.query.get_or_404(post_id)
        )
        db.session.add(comment)
        db.session.commit()
    return redirect(url_for("main.home"))

