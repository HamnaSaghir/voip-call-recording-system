import subprocess, sys
from config import VOICE_MODEL

def speak_to_file(text, out_path):
    subprocess.run([sys.executable, "-m", "piper", "--model", VOICE_MODEL, "--output_file", out_path],
                   input=text.encode("utf-8"), check=True, capture_output=True)
    return out_path
