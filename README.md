# 🤖 TuringLogic Bot Showcase

## Описание
Бот-витрина компании TuringLogic для демонстрации и продажи телеграм ботов.

## Функции
- 📋 Каталог ботов с ценами
- 🛒 Система заказов
- 👨‍💻 Поддержка клиентов
- 🏢 Информация о компании

## Установка
```bash
# Клонировать репозиторий
git clone https://github.com/TuringLogicRus/TuringLogicSuite.git
cd TuringLogicSuite/telegram-bots/showcase

# Установить зависимости
pip install -r requirements.txt

# Настроить конфигурацию
cp config/.env.example config/.env
# Отредактируйте config/.env - добавьте BOT_TOKEN
python src/main.py
# Вернемся в директорию бота
cd ~/TuringLogicSuite/telegram-bots/showcase

# Перепишем README правильно
cat > README.md << 'EOF'
# 🤖 TuringLogic Bot Showcase

## Описание
Бот-витрина компании TuringLogic для демонстрации и продажи телеграм ботов.

## Функции
- [x] Каталог ботов с ценами
- [x] Система заказов  
- [x] Поддержка клиентов
- [x] Информация о компании

## Установка
```bash
# Клонировать репозиторий
git clone https://github.com/TuringLogicRus/TuringLogicSuite.git
cd TuringLogicSuite/telegram-bots/showcase

# Установить зависимости
pip install -r requirements.txt

# Настроить конфигурацию
cp config/.env.example config/.env
# Отредактируйте config/.env - добавьте BOT_TOKEN
# 1. Удалите старый README
cd ~/TuringLogicSuite/telegram-bots/showcase
rm README.md

# 2. Создайте новый (скопируйте команду выше)
cat > README.md << 'EOF'
# 🤖 TuringLogic Bot Showcase

## Описание
Бот-витрина компании TuringLogic для демонстрации и продажи телеграм ботов.

## Функции
- [x] Каталог ботов с ценами
- [x] Система заказов  
- [x] Поддержка клиентов
- [x] Информация о компании

## Установка
```bash
# Клонировать репозиторий
git clone https://github.com/TuringLogicRus/TuringLogicSuite.git
cd TuringLogicSuite/telegram-bots/showcase

# Установить зависимости
pip install -r requirements.txt

# Настроить конфигурацию
cp config/.env.example config/.env
# Отредактируйте config/.env - добавьте BOT_TOKEN
python src/main.py
# Переходим в папку бота
cd ~/TuringLogicSuite/telegram-bots/showcase

# Исправляем README
cat > README.md << 'EOF'
# 🤖 TuringLogic Bot Showcase

## Описание
Бот-витрина компании TuringLogic для демонстрации и продажи телеграм ботов.

## Функции
- [x] Каталог ботов с ценами
- [x] Система заказов
- [x] Поддержка клиентов
- [x] Информация о компании

## Установка
```bash
# Клонировать репозиторий
git clone https://github.com/TuringLogicRus/TuringLogicSuite.git
cd TuringLogicSuite/telegram-bots/showcase

# Установить зависимости
pip install -r requirements.txt

# Настроить конфигурацию
cp config/.env.example config/.env
# Отредактируйте config/.env - добавьте BOT_TOKEN
python src/main.py
# Проверяем
python --version
# Должно быть Python 3.6+

# Если нет
pkg install python -y
# Устанавливаем
pip install pyTelegramBotAPI python-dotenv redis requests
# Переходим в папку бота
cd ~/TuringLogicSuite/telegram-bots/showcase

# Редактируем .env файл
cat > config/.env << 'EOF'
# TuringLogic Bot Showcase Configuration
# Токен получен от @BotFather

BOT_TOKEN=8413476629:AAEnIXCpMD0FK1RGFAhKBqaWU5q3MFxnXlw
ADMIN_ID=ваш_id_телеграм  # Можно узнать у @userinfobot

# Company
COMPANY_NAME=TuringLogic
COMPANY_WEBSITE=https://github.com/TuringLogicRus/TuringLogicSuite
COMPANY_EMAIL=info@turinglogic.ru
COMPANY_GITHUB=https://github.com/TuringLogicRus

# Bot Settings
BOT_NAME=TuringLogic Showcase Bot
BOT_VERSION=1.0.0
ENVIRONMENT=development

# Webhook (optional)
# WEBHOOK_URL=https://your-domain.com/webhook
# WEBHOOK_PORT=8443
