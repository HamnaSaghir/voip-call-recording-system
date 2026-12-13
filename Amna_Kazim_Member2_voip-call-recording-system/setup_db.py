from werkzeug.security import generate_password_hash
from db import get_db

db = get_db()
cur = db.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS calls (
    id INT AUTO_INCREMENT PRIMARY KEY,
    filename VARCHAR(255) NOT NULL UNIQUE,
    caller VARCHAR(20), callee VARCHAR(20),
    call_type VARCHAR(20) DEFAULT 'auto',
    call_time DATETIME, duration FLOAT DEFAULT 0,
    status VARCHAR(40) DEFAULT 'answered',
    transcript TEXT, summary TEXT)""")
cur.execute("""CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'agent')""")
for u, p, r in [("admin", "admin123", "admin"), ("agent", "agent123", "agent")]:
    cur.execute("INSERT IGNORE INTO users (username, password_hash, role) VALUES (%s,%s,%s)",
                (u, generate_password_hash(p), r))
db.commit()
db.close()
print("Database ready.")
