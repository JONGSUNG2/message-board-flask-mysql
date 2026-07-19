from tokenize import String

from flask import Blueprint, render_template, redirect, url_for, request

from prac.database import get_db

bp = Blueprint('post', __name__, url_prefix='/post')


@bp.route('/list')
def list():
    cursor = get_db().cursor()

    cursor.execute("""
        SELECT *
        FROM posts
    """)

    post_list = cursor.fetchall()


    return render_template('messageBoardList.html', post_list = post_list)

@bp.route('/create', methods = ['POST', ])
def create():
    conn = get_db()

    cursor = conn.cursor()

    title = request.form['title']
    content = request.form['content']

    cursor.execute("""
    INSERT INTO posts(title, content)
    VALUES(%s, %s)"""
                   ,(title, content))

    conn.commit()


    return redirect(url_for('post.list'))

@bp.route('/detail/<int:post_id>')
def detail(post_id):

    cursor = get_db().cursor()

    cursor.execute("""
    SELECT *
    FROM posts
    WHERE id = %s""",
                   post_id)

    post = cursor.fetchone()

    return render_template('messageBoardDetail.html', post = post)

@bp.route('/update/<int:post_id>', methods = ['POST', 'GET'])
def update(post_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM posts
    WHERE id = %s""",
                   post_id)

    post = cursor.fetchone()

    if request.method == 'GET':
        return render_template('messageBoardUpdate.html', post = post)

    elif request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        cursor.execute("""
        UPDATE posts
        SET title = %s, content = %s
        WHERE id = %s""",
                       (title, content, post_id))

        conn.commit()
        return redirect(url_for('post.list'))


@bp.route('/delete/<int:post_id>')
def delete(post_id):

    conn = get_db()

    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM posts
    WHERE id = %s""",
                   post_id)

    conn.commit()

    return redirect(url_for('post.list'))

@bp.route('/search', methods = ['POST',])
def search():

    cursor = get_db().cursor()

    search_type = request.form['search_type']
    keyword = request.form['keyword']

    if search_type == 'title':
        cursor.execute("""
        SELECT *
        FROM posts
        WHERE title LIKE %s""",
                       (f"%{keyword}%",))

    elif search_type == 'content':
        cursor.execute("""
        SELECT *
        FROM posts
        WHERE content LIKE %s""",
                       (f"%{keyword}%",))

    elif search_type == 'all':
        cursor.execute("""
        SELECT *
        FROM posts
        WHERE title LIKE %s
        OR content LIKE %s""",
                       (f"%{keyword}%", (f"%{keyword}%",)))

    post_list = cursor.fetchall()

    return render_template('messageBoardList.html', post_list = post_list)