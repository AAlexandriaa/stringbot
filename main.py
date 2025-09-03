import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import asyncio

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Токен бота
BOT_TOKEN = "8401143705:AAHJqxLLYaSlV878vVYRTj41TrazfV2uGC0"


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик текстовых сообщений"""
    # Получаем текст сообщения
    message_text = update.message.text

    # Разделяем на строки и убираем пустые
    lines = [line.strip() for line in message_text.strip().split('\n') if line.strip()]

    # Отправляем каждую строку отдельным сообщением
    for line in lines:
        await update.message.reply_text(line)
        await asyncio.sleep(0.1)


def main():
    # Создаем приложение
    app = Application.builder().token(BOT_TOKEN).build()

    # Добавляем обработчик для всех текстовых сообщений
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # Запускаем бота
    print("Бот запущен...")
    app.run_polling()


if __name__ == '__main__':
    main()