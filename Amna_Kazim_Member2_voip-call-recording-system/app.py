import os
from functools import wraps
from flask import Flask, render_template, request, redirect, session, url_for, send_from_directory, abort
from werkzeug.security import check_password_hash
from config import RECORDINGS_DIR, PROMPTS_DIR, SECRET_KEY
from db import get_db
from tts import speak_to_file

app = Flask(__name__)
app.secret_key = SECRET_KEY

def login_required(f):
    @wraps(f)
    def wrapper(*a, **k):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*a, **k)
    return wrapper

def safe_name(fn):
    if "/" in fn or "\\" in fn or not fn.endswith(".wav"):
        abort(404)
    return fn

@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        db = get_db(); cur = db.cursor()
        cur.execute("SELECT * FROM users WHERE username=%s", (request.form.get("username", "").strip(),))
        user = cur.fetchone(); db.close()
        if user and check_password_hash(user["password_hash"], request.form.get("password", "")):
            session["user"] = user["username"]; session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        error = "Wrong username or password."
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db(); cur = db.cursor()
    cur.execute("SELECT * FROM calls ORDER BY call_time DESC")
    calls = cur.fetchall()
    cur.execute("""SELECT COUNT(*) AS total,
        SUM(CASE WHEN status='handled by AI' THEN 1 ELSE 0 END) AS ai,
        SUM(CASE WHEN status='transferred to agent' THEN 1 ELSE 0 END) AS transferred,
        ROUND(AVG(duration),1) AS avg_dur FROM calls""")
    stats = cur.fetchone(); db.close()
    return render_template("dashboard.html", calls=calls, stats=stats, role=session.get("role"))

@app.route("/play/<filename>")
@login_required
def play(filename):
    return send_from_directory(RECORDINGS_DIR, safe_name(filename), mimetype="audio/wav")

@app.route("/download/<filename>")
@login_required
def download(filename):
    return send_from_directory(RECORDINGS_DIR, safe_name(filename), as_attachment=True)

@app.route("/speak/<int:call_id>")
@login_required
def speak(call_id):
    db = get_db(); cur = db.cursor()
    cur.execute("SELECT caller, summary FROM calls WHERE id=%s", (call_id,))
    row = cur.fetchone(); db.close()
    if not row:
        abort(404)
    fn = f"summary_{call_id}.wav"
    speak_to_file(f"Call from {row['caller']}. Summary: {row['summary']}", os.path.join(PROMPTS_DIR, fn))
    return send_from_directory(PROMPTS_DIR, fn, mimetype="audio/wav")

@app.route("/delete/<int:call_id>", methods=["POST"])
@login_required
def delete(call_id):
    if session.get("role") != "admin":
        abort(403)
    db = get_db(); cur = db.cursor()
    cur.execute("DELETE FROM calls WHERE id=%s", (call_id,))
    db.commit(); db.close()
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
