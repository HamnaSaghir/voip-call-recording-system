"""Pipeline: import recordings, transcribe with Whisper, summarise with rules."""
import os
import re
import wave

from config import RECORDINGS_DIR, WHISPER_MODEL
from db import get_db

# Filename: [MANUAL-]YYYYMMDD-HHMMSS-caller-callee-uniqueid.wav
NAME_RE = re.compile(r"^(?:MANUAL-)?(\d{8})-(\d{6})-(\d+)-(\d+)-(.+)\.wav$")


def load_routes():
    """routes.log lines: <uniqueid> ai   or   <uniqueid> transferred"""
    routes = {}
    path = os.path.join(RECORDINGS_DIR, "routes.log")
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                parts = line.split()
                if len(parts) == 2:
                    routes[parts[0]] = parts[1]
    return routes


def duration_of(path):
    """Length of a WAV file in seconds."""
    try:
        with wave.open(path, "rb") as w:
            return round(w.getnframes() / w.getframerate(), 2)
    except Exception:
        return 0.0


def import_new(db):
    """Step 1: one database row per new recording file."""
    cur = db.cursor()
    routes = load_routes()
    added = 0
    for fn in sorted(os.listdir(RECORDINGS_DIR)):
        m = NAME_RE.match(fn)
        if not m:
            continue
        d, t, caller, callee, uid = m.groups()
        call_time = f"{d[:4]}-{d[4:6]}-{d[6:]} {t[:2]}:{t[2:4]}:{t[4:]}"
        call_type = "manual" if fn.startswith("MANUAL-") else "auto"
        status = "answered"
        if callee == "2000":
            status = {"ai": "handled by AI",
                      "transferred": "transferred to agent"}.get(routes.get(uid), "answered")
        cur.execute(
            "INSERT IGNORE INTO calls (filename, caller, callee, call_type, call_time, duration, status) "
            "VALUES (%s, %s, %s, %s, %s, %s, %s)",
            (fn, caller, callee, call_type, call_time,
             duration_of(os.path.join(RECORDINGS_DIR, fn)), status),
        )
        added += cur.rowcount
    db.commit()
    print(f"Imported {added} new recording(s).")


def transcribe_pending(db):
    """Step 2: Whisper speech-to-text for rows with no transcript."""
    cur = db.cursor()
    cur.execute("SELECT id, filename FROM calls WHERE transcript IS NULL OR transcript = ''")
    rows = cur.fetchall()
    if not rows:
        print("No calls need transcription.")
        return
    try:
        import whisper
    except ImportError:
        print("Whisper not installed: transcripts skipped.")
        return
    model = whisper.load_model(WHISPER_MODEL)
    for r in rows:
        try:
            text = model.transcribe(os.path.join(RECORDINGS_DIR, r["filename"]), fp16=False)["text"].strip()
        except Exception as e:
            print("Transcription failed:", r["filename"], e)
            continue
        cur.execute("UPDATE calls SET transcript=%s WHERE id=%s",
                    (text or "(no speech detected)", r["id"]))
        db.commit()
        print("Transcribed:", r["filename"])


def summarise_pending(db):
    """Step 3: rule-based summaries from status and transcript."""
    cur = db.cursor()
    cur.execute("SELECT id, transcript, status FROM calls WHERE summary IS NULL OR summary = ''")
    rows = cur.fetchall()
    for r in rows:
        if r["status"] == "transferred to agent":
            s = "Caller asked for a human agent and was transferred to extension 1001."
        elif r["status"] == "handled by AI":
            s = "Caller used the automated menu; handled by AI."
        else:
            parts = [x.strip() for x in (r["transcript"] or "").split(".") if x.strip()]
            s = (". ".join(parts[:2]) + ".") if parts else "No speech detected."
        cur.execute("UPDATE calls SET summary=%s WHERE id=%s", (s, r["id"]))
    db.commit()
    print(f"Summarised {len(rows)} call(s).")


if __name__ == "__main__":
    db = get_db()
    import_new(db)
    transcribe_pending(db)
    summarise_pending(db)
    db.close()
    print("Pipeline finished.")
