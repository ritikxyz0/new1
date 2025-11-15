import subprocess
from telegram.ext import ApplicationBuilder, MessageHandler, filters

TOKEN = "8419025231:AAFdAVLJaBUEo1Js5qoPLE8rOvuSB6EUJlw"

async def run_python(update, context):
    document = update.message.document

    if document and document.file_name.endswith(".py"):
        file = await document.get_file()
        file_path = await file.download_to_drive()

        try:
            result = subprocess.run(
                ["python3", file_path],
                capture_output=True,
                text=True,
                timeout=20
            )
            output = result.stdout + "\n" + result.stderr

        except Exception as e:
            output = str(e)

        if not output.strip():
            output = "Script ran successfully (no output)"

        await update.message.reply_text(output)
    else:
        await update.message.reply_text("Please send a .py file!")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.Document.ALL, run_python))

app.run_polling()
