import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
import os

TOKEN = "8413476629:AAEnIXCpMD0FK1RGFAhKBqaWU5q3MFxnXlw"
bot = telebot.TeleBot(TOKEN)

# ГЛАВНОЕ МЕНЮ
def main_menu():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("🤖 КАТАЛОГ БОТОВ", callback_data="catalog"),
        InlineKeyboardButton("🏢 О КОМПАНИИ", callback_data="about"),
        InlineKeyboardButton("📞 КОНТАКТЫ", callback_data="contacts"),
        InlineKeyboardButton("⭐ ПОРТФОЛИО", callback_data="portfolio"),
        InlineKeyboardButton("📝 ЗАКАЗАТЬ", callback_data="order"),
        InlineKeyboardButton("💎 УСЛУГИ", callback_data="services")
    )
    return keyboard

# КАТАЛОГ
def catalog_menu():
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(
        InlineKeyboardButton("🛒 Магазин с оплатой - 15 000₽", callback_data="item_shop"),
        InlineKeyboardButton("📅 Бот записи - 12 000₽", callback_data="item_booking"),
        InlineKeyboardButton("💬 Поддержка AI - 10 000₽", callback_data="item_support"),
        InlineKeyboardButton("📊 CRM система - 25 000₽", callback_data="item_crm"),
        InlineKeyboardButton("⬅️ НАЗАД", callback_data="back_menu")
    )
    return keyboard

# КОМАНДА /start
@bot.message_handler(commands=['start'])
def start_command(message):
    welcome = """
🏢 *ДОБРО ПОЖАЛОВАТЬ В TURINGLOGIC!*

*Премиум-разработка Telegram ботов для бизнеса*

🎯 *НАШИ ПРЕИМУЩЕСТВА:*
• Профессиональный код • Поддержка 24/7
• Индивидуальный дизайн • Гарантия 1 год
• Быстрый запуск (от 3 дней)

👇 *Выберите раздел:*
    """
    bot.send_message(message.chat.id, welcome, parse_mode="Markdown", reply_markup=main_menu())

# ОБРАБОТЧИК КНОПОК
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    chat_id = call.message.chat.id
    
    if call.data == "catalog":
        text = "🤖 *КАТАЛОГ ГОТОВЫХ РЕШЕНИЙ*\n\nВыберите тип бота:"
        bot.edit_message_text(text, chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=catalog_menu())
    
    elif call.data == "about":
        text = """
🏢 *TURINGLOGIC - РАЗРАБОТКА БОТОВ ПРЕМИУМ-КЛАССА*

*О КОМПАНИИ:*
Основана в 2020 году. Специализируемся на создании интеллектуальных Telegram-ботов для автоматизации бизнес-процессов.

*СТАТИСТИКА:*
✓ 150+ реализованных проектов
✓ 98% довольных клиентов
✓ Средний срок разработки: 5 дней
✓ Команда: 8 разработчиков

*ТЕХНОЛОГИИ:*
Python, AIOgram, PostgreSQL, Redis, Docker, Kubernetes
        """
        bot.edit_message_text(text, chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup().add(InlineKeyboardButton("⬅️ НАЗАД", callback_data="back_menu")))
    
    elif call.data == "contacts":
        text = """
📞 *КОНТАКТЫ TURINGLOGIC*

*СВЯЗЬ С НАМИ:*
📍 Telegram: @TuringLogicSupport
📧 Email: support@turinglogic.com
🌐 Сайт: turinglogic.com
☎️ Телефон: +7 (XXX) XXX-XX-XX

*РЕЖИМ РАБОТЫ:*
Пн-Пт: 9:00-21:00
Сб-Вс: 10:00-18:00

*СОЦИАЛЬНЫЕ СЕТИ:*
[Канал](https://t.me/turinglogic) | [Группа](https://t.me/turinglogic_chat)
        """
        bot.edit_message_text(text, chat_id, call.message.message_id, parse_mode="Markdown", disable_web_page_preview=True, reply_markup=InlineKeyboardMarkup().add(InlineKeyboardButton("💬 НАПИСАТЬ", url="https://t.me/TuringLogicSupport")).add(InlineKeyboardButton("⬅️ НАЗАД", callback_data="back_menu")))
    
    elif call.data == "order":
        text = "📝 *ДЛЯ ЗАКАЗА БОТА:*\n\n1. Напишите нам в @TuringLogicSupport\n2. Или оставьте заявку через /order\n3. Мы свяжемся в течение 15 минут!"
        bot.send_message(chat_id, text, parse_mode="Markdown")
    
    elif call.data.startswith("item_"):
        items = {
            "item_shop": ["🛒 МАГАЗИН С ОПЛАТОЙ", "15 000₽", "Корзина, оплата, CRM, админ-панель"],
            "item_booking": ["📅 БОТ ЗАПИСИ", "12 000₽", "Календарь, напоминания, Google-интеграция"],
            "item_support": ["💬 ПОДДЕРЖКА AI", "10 000₽", "ИИ-ассистент, база знаний, автовыборка"],
            "item_crm": ["📊 CRM СИСТЕМА", "25 000₽", "Аналитика, отчеты, интеграция с 1C"]
        }
        item = items.get(call.data, ["Неизвестно", "0₽", ""])
        text = f"""
*{item[0]}*

💰 *Цена:* {item[1]}
📋 *Функции:* {item[2]}

*ВКЛЮЧЕНО:*
✓ Установка и настройка
✓ Техническая документация
✓ 1 месяц поддержки
✓ Обучение сотрудников

*СРОК РАЗРАБОТКИ:* 3-7 дней
        """
        keyboard = InlineKeyboardMarkup(row_width=2)
        keyboard.add(
            InlineKeyboardButton("💳 ЗАКАЗАТЬ", callback_data="buy_" + call.data),
            InlineKeyboardButton("💬 КОНСУЛЬТАЦИЯ", url="https://t.me/TuringLogicSupport"),
            InlineKeyboardButton("⬅️ НАЗАД", callback_data="catalog")
        )
        bot.edit_message_text(text, chat_id, call.message.message_id, parse_mode="Markdown", reply_markup=keyboard)
    
    elif call.data == "back_menu":
        start_command(call.message)

# КОМАНДА /order
@bot.message_handler(commands=['order'])
def order_command(message):
    text = """
📋 *ФОРМА ЗАКАЗА*

Для оформления заявки отправьте:
1. *Ваше имя*
2. *Контакт (Telegram/телефон)*
3. *Тип нужного бота*

*ИЛИ* просто напишите сообщение с текстом "Заявка", и мы с вами свяжемся!
    """
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

print("🤖 БОТ ЗАПУЩЕН! Ожидание сообщений...")
bot.polling(none_stop=True)
