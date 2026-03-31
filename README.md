# 🛡️ Honey-Pi: SSH Threat Intelligence Honeypot

A high-interaction Python-based honeypot designed to decoy, capture, and analyze SSH brute-force attacks.

## 📊 How it Works
1. **Listen:** The script opens a port on `2222`.
2. **Capture:** It intercepts `Username` and `Password` from login attempts.
3. **Log:** Data is saved to `attacks.log`.
4. **Analyze:** `analytics.py` shows you the most common attack patterns.

## 🚀 Setup
1. `pip install -r requirements.txt`
2. `python honeypot.py`
3. Test it: `ssh root@localhost -p 2222`

## 🔒 Disclaimer
For educational purposes only. Do not use for illegal activities.
