# VoIP Call Recording and Management System - PBX Module

Group 11 | Computer Networks project
Module: PBX and VoIP server (Member 1)

## What this module does
- Runs an Asterisk PBX on a Kali Linux VM (host OS: Fedora)
- Provides 4 SIP extensions (1001-1004) using PJSIP
- Records every call automatically with MixMonitor (WAV files)
- Manual recording on demand by dialling `*1` + extension (e.g. `*11002`)

## Structure
```
config/pjsip.conf         4 SIP extensions + UDP transport
config/extensions.conf    dialplan with automatic and manual recording
scripts/install.sh        installs Asterisk and deploys configs
scripts/verify.sh         prints status output for screenshots
screenshots/              report screenshots
```

## Quick start (Kali / Debian / Ubuntu)
```bash
git clone <your-repo-url>
cd voip-pbx-member1
sudo bash scripts/install.sh
sudo bash scripts/verify.sh
```

## Softphone settings
| Extension | Username | Password |
|---|---|---|
| 1001 | 1001 | Ext1001Pass |
| 1002 | 1002 | Ext1002Pass |
| 1003 | 1003 | Ext1003Pass |
| 1004 | 1004 | Ext1004Pass |

Server/Domain: the VM's IP (`ip a`), Transport: UDP, Port: 5060

## Recordings
Saved to `/var/spool/asterisk/monitor/` as
`YYYYMMDD-HHMMSS-caller-callee-uniqueid.wav` (manual ones start with `MANUAL-`).

## Ports
- SIP: 5060/UDP
- RTP: 10000-20000/UDP

## Note
Passwords here are for a lab demo only. Never reuse them in production.
