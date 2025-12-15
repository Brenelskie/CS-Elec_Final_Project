# app/routes.py
from flask import Blueprint, request, jsonify, make_response
from flask_jwt_extended import jwt_required, create_access_token
from app.db import get_db_connection
from app.utils import validate_book_data, to_xml

bp = Blueprint("api", __name__)

# -------------------------
# HEALTH CHECK (REQUIRED)
# -------------------------
@bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


# -------------------------
# HOME / API ROOT
# -------------------------
@bp.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Books REST API is running",
        "status": "ok"
    }), 200


# -------------------------
# DEMO USER LOGIN (JWT)
# -------------------------
DEMO_USER = {"username": "admin", "password": "admin123"}

@bp.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    if data.get("username") == DEMO_USER["username"] and data.get("password") == DEMO_USER["password"]:
        token = create_access_token(identity=data["username"])
        return jsonify({"access_token": token}), 200
    return jsonify({"error": "Invalid credentials"}), 401


# -------------------------
# LIST BOOKS
# -------------------------
@bp.route("/books", methods=["GET"])
def list_books():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT * FROM books")
        books = cur.fetchall()
        return jsonify({"books": books}), 200
    finally:
        cur.close()
        conn.close()


# -------------------------
# SEARCH BOOKS
# -------------------------
@bp.route("/books/search", methods=["GET"])
def search_books():
    title = request.args.get("title", "")
    author = request.args.get("author", "")

    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(
            "SELECT * FROM books WHERE title LIKE %s AND author LIKE %s",
            (f"%{title}%", f"%{author}%")
        )
        results = cur.fetchall()
        return jsonify({"results": results}), 200
    finally:
        cur.close()
        conn.close()


# -------------------------
# GET SINGLE BOOK
# -------------------------
@bp.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT * FROM books WHERE id=%s", (book_id,))
        book = cur.fetchone()
        if not book:
            return jsonify({"error": "Book not found"}), 404
        return jsonify(book), 200
    finally:
        cur.close()
        conn.close()


# -------------------------
# CREATE BOOK (JWT)
# -------------------------
@bp.route("/books", methods=["POST"])
@jwt_required()
def create_book():
    data = request.get_json() or {}
    valid, errors = validate_book_data(data, required=True)
    if not valid:
        return jsonify({"errors": errors}), 400

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            """
            INSERT INTO books (title, author, genre, year_published, description)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                data["title"],
                data["author"],
                data.get("genre", ""),
                data.get("year_published", 0),
                data.get("description", "")
            )
        )
        conn.commit()
        return jsonify({"id": cur.lastrowid}), 201
    finally:
        cur.close()
        conn.close()


# -------------------------
# UPDATE BOOK (JWT)
# -------------------------
@bp.route("/books/<int:book_id>", methods=["PUT"])
@jwt_required()
def update_book(book_id):
    data = request.get_json() or {}

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "UPDATE books SET title=%s WHERE id=%s",
            (data.get("title"), book_id)
        )
        conn.commit()
        return jsonify({"message": "updated"}), 200
    finally:
        cur.close()
        conn.close()


# -------------------------
# DELETE BOOK (JWT)
# -------------------------
@bp.route("/books/<int:book_id>", methods=["DELETE"])
@jwt_required()
def delete_book(book_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM books WHERE id=%s", (book_id,))
        conn.commit()
        return jsonify({"message": "deleted"}), 200
    finally:
        cur.close()
        conn.close()
