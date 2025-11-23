from telegram import Bot, Update
from telegram.ext import Application
import asyncio
import os

# Your bot token from @BotFather
TOKEN = os.getenv("TOKEN")          
# Your personal user ID (the number like 274653756)
YOUR_ID = int(os.getenv("YOUR_ID"))  

async def main():
    bot = Bot(token=TOKEN)
    
    # Send message to your user ID the moment the bot starts
    await bot.send_message(
        chat_id=YOUR_ID,
        text="Yo bro! Test successful 🔥\nYour bot just messaged you using only your numeric user ID.\nEven if you never started me."
    )
    print(f"Message sent to {YOUR_ID}")

if __name__ == "__main__":
    # For Render web process (keeps dyno alive)
    import threading
    threading.Thread(target=asyncio.run, args=(main(),), daemon=True).start()
    
    # Dummy Flask app so Render doesn't kill the dyno
    from flask import Flask
    app = Flask(__name__)
    
    @app.route('/')
    def home():
        return "Bot is alive bro!"
    
    # Render uses port from environment
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)