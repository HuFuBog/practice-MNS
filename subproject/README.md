# Python: How To Make A Reddit Bot 🤖

Telegram-бот на Python, реализованный по туториалу
«Python: How To Make A Reddit Bot»
(https://youtu.be/krTUf7BpTc0?si=keozWcW_kgAClxhP)

Бот получает топовые посты из любого сабреддита по запросу пользователя
и отправляет их прямо в Telegram.

## Команды и кнопки

| Команда / кнопка | Описание |
|---|---|
| `/start` | Приветствие и главное меню |
| 🔍 Найти посты | Ввести название сабреддита |
| 🔥 Горячее | Топ за день (hot) |
| ⭐ Лучшее | Топ за всё время (top) |
| 🆕 Новое | Свежие посты (new) |
| ℹ️ Помощь | Справка по командам |

## Требования

- Python 3.10+
- Аккаунт Reddit и приложение (https://www.reddit.com/prefs/apps)
- Токен Telegram-бота от @BotFather

## Установка и запуск

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Откройте `reddit_bot.py` и заполните переменные:
   ```python
   BOT_TOKEN = 'ваш_токен_telegram'
   REDDIT_CLIENT_ID = 'ваш_client_id'
   REDDIT_CLIENT_SECRET = 'ваш_client_secret'
   REDDIT_USER_AGENT = 'RedditBot/1.0 by YourUsername'
   ```

3. Запустите:
   ```bash
   python reddit_bot.py
   ```

## Авторы

Дудченко Яна Игоревна, Илюшина Ольга Родионовна  
Группа 251-335, Московский Политех, 2026
