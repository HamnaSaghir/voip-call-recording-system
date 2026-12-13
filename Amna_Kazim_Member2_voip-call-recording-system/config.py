import os
BASE = os.path.dirname(os.path.abspath(__file__))
DB_HOST = "localhost"
DB_USER = "voipapp"
DB_PASS = "voip123"
DB_NAME = "voip_ai"
RECORDINGS_DIR = os.path.join(BASE, "recordings")
PROMPTS_DIR = os.path.join(BASE, "prompts")
VOICE_MODEL = os.path.join(BASE, "voices", "en_US-lessac-medium.onnx")
SECRET_KEY = "demo-secret-change-me"
WHISPER_MODEL = "base"
