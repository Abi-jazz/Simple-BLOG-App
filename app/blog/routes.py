from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from . import blog
from app.models import  db, Post

@blog.route('/home')
@login_required
def home():
    # posts = Post.query.all()
    posts = Post.query.order_by(Post.created_at.desc()).all()  # Adjust ordering as needed
    return render_template("blog.html", posts=posts)

@blog.route('/create_post', methods = ['GET','POST'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        post = Post(title=title,content=content, user_id=current_user.id)

        db.session.add(post)
        db.session.commit()
        flash("Post created successfully!", "success")
        return redirect(url_for('blog.home'))
    
    return render_template("create_post.html")

@blog.route('/delete<int:id>')
@login_required
def delete(id):
    post = Post.query.get_or_404(id)
    if post.author != current_user:
        return "Unauthorized",403
    db.session.delete(post)
    db.session.commit()
    flash("Post Deleted!", "danger")
    return redirect(url_for('blog.home'))

@blog.route('/edit<int:id>', methods=['GET','POST'])
@login_required
def edit(id):
    post = Post.query.get_or_404(id)
    if post.author != current_user:
        return "Unauthorized", 403
    if request.method == 'POST':
        post.title = request.form.get('title')
        post.content = request.form.get('content')
        db.session.commit()
        flash("Post Updated!", "success")
        return redirect(url_for('blog.home'))
    return render_template('edit.html', post = post)