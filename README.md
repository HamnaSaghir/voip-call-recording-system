VoIP Call Recording and Management System - PBX Module

Group 3 | Computer Networks project
Module: PBX and VoIP server (Member 1)

What this module does

• Runs an Asterisk PBX on a Kali Linux VM (host OS: Fedora)
• Provides 4 SIP extensions (1001-1004) using PJSIP
• Records every call automatically with MixMonitor (WAV files)
• Manual recording on demand by dialling *1 + extension (e.g. *11002)

Structure

config/pjsip.conf         4 SIP extensions + UDP transport
config/extensions.conf    dialplan with automatic and manual recording
scripts/install.sh        installs Asterisk and deploys configs
scripts/verify.sh         prints status output for screenshots
screenshots/              report screenshots

Quick start (Kali / Debian / Ubuntu)

bash
git clone <your-repo-url>
cd voip-pbx-member1
sudo bash scripts/install.sh
sudo bash scripts/verify.sh
Use code with caution.

Softphone settings


Extension	Username	Password
1001
	1001	Ext1001Pass
1002
	1002	Ext1002Pass
1003
	1003	Ext1003Pass
1004
	1004	Ext1004Pass
Server/Domain: the VM's IP (ip a), Transport: UDP, Port: 5060
		

Recordings

Saved to /var/spool/asterisk/monitor/ as
YYYYMMDD-HHMMSS-caller-callee-uniqueid.wav (manual ones start with MANUAL-).

Ports

• SIP: 5060/UDP
• RTP: 10000-20000/UDP

Note

Passwords here are for a lab demo only. Never reuse them in production.

AI Pipeline & Web Dashboard (Member 2 — Amna Kazim)


What this module does

• Provides a role-based Flask web dashboard (admin and agent logins) to view call logs, play/download recordings, and delete entries
• Automatically imports new call recordings into a MySQL database (voip_ai)
• Transcribes call audio using OpenAI Whisper and generates rule-based call summaries
• Converts call summaries and IVR prompts into speech using Piper TTS (en_US-lessac-medium.onnx)

Structure

app.py                   Flask web server and authentication routes
config.py                Database, directory, and model paths
db.py                    MySQL connection helper
setup_db.py              Creates calls/users tables and default accounts
pipeline.py              Imports recordings, runs Whisper STT, and generates summaries
tts.py                   Piper text-to-speech wrapper
make_prompts.py          Generates 8kHz mono IVR prompt WAV files
templates/login.html     Login page
templates/dashboard.html Call logs, stats, and audio playback UI

Quick start

bash
python3 setup_db.py
python3 make_prompts.py
python3 pipeline.py
python3 app.py
Use code with caution.

Dashboard login credentials


Role	Username	Password
Admin
	admin	admin123
Agent
	agent	agent123

• Web URL: http://<server-ip>:5000






















