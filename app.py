import os
from pathlib import Path
from typing import List

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp", "bmp"}

def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    upload_folder = os.environ.get(
        "UPLOAD_FOLDER", os.path.join(app.root_path, "uploads")
    )
    app.config["UPLOAD_FOLDER"] = upload_folder
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB limit

    Path(upload_folder).mkdir(parents=True, exist_ok=True)

    password = os.environ.get("ADMIN_PASSWORD", "changeme")

    def allowed_file(filename: str) -> bool:
        return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

    def require_authentication() -> bool:
        return bool(session.get("authenticated"))

    @app.route("/", methods=["GET", "POST"])
    def login():
        if require_authentication():
            return redirect(url_for("gallery"))

        error = None
        if request.method == "POST":
            if request.form.get("password") == password:
                session["authenticated"] = True
                return redirect(url_for("gallery"))
            error = "Incorrect password. Try again."
        return render_template("login.html", error=error)

    @app.route("/gallery")
    def gallery():
        if not require_authentication():
            return redirect(url_for("login"))

        files: List[str] = []
        for filename in sorted(os.listdir(app.config["UPLOAD_FOLDER"])):
            if allowed_file(filename):
                files.append(filename)
        image_urls = [url_for("uploaded_file", filename=filename) for filename in files]
        return render_template("gallery.html", image_urls=image_urls)

    @app.route("/upload", methods=["POST"])
    def upload_file():
        if not require_authentication():
            return redirect(url_for("login"))

        file = request.files.get("file")
        if not file or file.filename == "":
            flash("Please choose an image to upload.")
            return redirect(url_for("gallery"))

        if not allowed_file(file.filename):
            flash("Unsupported file type. Upload PNG, JPG, JPEG, GIF, WEBP, or BMP images.")
            return redirect(url_for("gallery"))

        filename = secure_filename(file.filename)
        destination = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(destination):
            filename = f"{base}_{counter}{ext}"
            destination = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            counter += 1

        file.save(destination)
        flash("Image uploaded successfully.")
        return redirect(url_for("gallery"))

    @app.route("/uploads/<path:filename>")
    def uploaded_file(filename: str):
        if not require_authentication():
            return redirect(url_for("login"))
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
