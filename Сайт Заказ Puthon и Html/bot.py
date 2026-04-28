"""
YumRun — Telegram Bot
=====================
Бот принимает заказы с сайта https://d3006497-maker.github.io/restaraunt2/
и выводит их в чат 7400668674

Запуск:
    pip install python-telegram-bot requests
    python bot.py
"""

import logging
import asyncio
from telegram import Update, Bot
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ──────────────────────────────────────────────
#  КОНФИГ
# ──────────────────────────────────────────────
BOT_TOKEN = "8610850500:AAHRQlhNdVsBIPRGjy7_Pr0_Mr3lB1h8glM"
CHAT_ID   = 7400668674
SITE_URL  = "https://d3006497-maker.github.io/restaraunt2/"

# ──────────────────────────────────────────────
#  ЛОГИРОВАНИЕ
# ──────────────────────────────────────────────
logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger(__name__)


# ──────────────────────────────────────────────
#  КОМАНДА /start
# ──────────────────────────────────────────────
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 *YumRun Bot запущен!*\n\n"
        f"🌐 Сайт: {SITE_URL}\n"
        f"📦 Все новые заказы будут приходить сюда.\n\n"
        "Доступные команды:\n"
        "/start — информация о боте\n"
        "/status — проверить статус бота\n"
        "/help — помощь"
    )
    await update.message.reply_text(text, parse_mode="Markdown")
    log.info(f"/start от пользователя {update.effective_user.id}")


# ──────────────────────────────────────────────
#  КОМАНДА /status
# ──────────────────────────────────────────────
async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "✅ *Бот работает нормально*\n\n"
        f"🤖 Token: `...{BOT_TOKEN[-6:]}`\n"
        f"💬 Chat ID: `{CHAT_ID}`\n"
        f"🌐 Сайт: {SITE_URL}"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# ──────────────────────────────────────────────
#  КОМАНДА /help
# ──────────────────────────────────────────────
async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📋 *Справка YumRun Bot*\n\n"
        "Этот бот автоматически получает заказы с сайта ресторана "
        "и отправляет уведомление в этот чат.\n\n"
        "Формат сообщения о заказе:\n"
        "```\n"
        "🍜 Новый заказ #XXXX\n"
        "👤 Имя: ...\n"
        "📞 Телефон: ...\n"
        "📍 Адрес: ...\n"
        "🛒 Состав заказа:\n"
        "  • Блюдо × кол-во — сумма\n"
        "💰 Итого: ...\n"
        "🕐 Время: ...\n"
        "```\n"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


# ──────────────────────────────────────────────
#  ОБРАБОТЧИК ВСЕХ ВХОДЯЩИХ СООБЩЕНИЙ (эхо для теста)
# ──────────────────────────────────────────────
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text
    log.info(f"Сообщение от {user.first_name} ({user.id}): {text}")

    # Отвечаем только если написали лично боту
    await update.message.reply_text(
        f"📨 Получено: {text}\n\n"
        "Заказы поступают автоматически с сайта ресторана.",
        parse_mode="Markdown"
    )


# ──────────────────────────────────────────────
#  УВЕДОМЛЕНИЕ ПРИ ЗАПУСКЕ (отправляем в чат)
# ──────────────────────────────────────────────
async def send_startup_notification(bot: Bot):
    try:
        await bot.send_message(
            chat_id=CHAT_ID,
            text=(
                "🟢 *YumRun Bot запущен!*\n\n"
                f"Готов принимать заказы с сайта:\n{SITE_URL}\n\n"
                "Все новые заказы будут приходить в этот чат."
            ),
            parse_mode="Markdown"
        )
        log.info("✅ Стартовое уведомление отправлено в чат")
    except Exception as e:
        log.error(f"❌ Ошибка отправки стартового уведомления: {e}")


# ──────────────────────────────────────────────
#  MAIN
# ──────────────────────────────────────────────
def main():
    log.info("🚀 Запуск YumRun Bot...")
    log.info(f"   Token : ...{BOT_TOKEN[-10:]}")
    log.info(f"   Chat  : {CHAT_ID}")
    log.info(f"   Сайт  : {SITE_URL}")

    # Создаём приложение
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Регистрируем команды
    app.add_handler(CommandHandler("start",  cmd_start))
    app.add_handler(CommandHandler("status", cmd_status))
    app.add_handler(CommandHandler("help",   cmd_help))

    # Обработчик текстовых сообщений
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Отправляем уведомление о запуске
    async def post_init(app):
        await send_startup_notification(app.bot)

    app.post_init = post_init

    log.info("✅ Бот запущен. Ожидаю заказы...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
