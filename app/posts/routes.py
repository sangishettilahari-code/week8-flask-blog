from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models import Post
from app.posts.forms import PostForm

posts_bp = Blueprint("posts", __name__)

@posts_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=current_user
        )
        db.session.add(post)
        db.session.commit()
        return redirect(url_for("main.home"))
    return render_template("posts/create.html", form=form)
