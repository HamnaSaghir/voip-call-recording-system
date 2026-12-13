import os, subprocess
from config import PROMPTS_DIR
from tts import speak_to_file

PROMPTS = {
    "ivr_menu": "Welcome to the VoIP contact center. Press 1 for your account balance. Press 2 to speak to a human agent.",
    "balance_reply": "Your balance is fifty dollars. Thank you for calling.",
    "transfer_msg": "Please hold while I connect you to a human agent.",
}
os.makedirs(PROMPTS_DIR, exist_ok=True)
for name, text in PROMPTS.items():
    raw = os.path.join(PROMPTS_DIR, name + "_raw.wav")
    final = os.path.join(PROMPTS_DIR, name + ".wav")
    speak_to_file(text, raw)
    subprocess.run(["sox", raw, "-r", "8000", "-c", "1", final], check=True)
    print("Made", final)
