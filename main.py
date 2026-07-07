from pyrogram import Client, filters

app = Client(
    "movie_bot",
    api_id=30720045
    api_hash=7da4766c31bde024f36be559cc38df8b
    bot_token=8949201939:AAGWrwODK9dwZYHvCFP7VplC89Df77aSSes
)

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text("Welcome!")

app.run()
