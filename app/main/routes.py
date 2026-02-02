from flask import Blueprint, render_template
from app.models import Post

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():
    posts = Post.query.order_by(Post.timestamp.desc()).all()
    return render_template("main/home.html", posts=posts)

