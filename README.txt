INTRO NURSING QUIZ BOT
======================

Contents
- bot.py: Telegram quiz bot source
- requirements.txt: Python dependency

Question scope
- Introduction section only from the uploaded Nursing Question Bank For Final Exam.pdf
- 28 True/False questions
- 19 MCQs
- Questions and options are randomized.
- One question appears at a time, with instant correction and a short explanation.
- Final score is shown at the end.

IMPORTANT TOKEN SECURITY
1. Do not paste your Telegram bot token into a public chat, GitHub, or a screenshot.
2. Set the token as an environment variable named BOT_TOKEN in your hosting service.
3. If a token was ever exposed, revoke it with BotFather and use the replacement token.

Run locally
1. Install Python 3.10 or newer.
2. In a terminal, run: pip install -r requirements.txt
3. Set BOT_TOKEN to the token from BotFather.
   Linux/macOS: export BOT_TOKEN="YOUR_TOKEN"
   Windows PowerShell: $env:BOT_TOKEN="YOUR_TOKEN"
4. Run: python bot.py

The bot must run on an always-on hosting service to remain available 24/7.
This package contains the bot program; it does not itself host or deploy the bot.
