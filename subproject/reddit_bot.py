import telebot
from telebot import types
import praw

# ─── Настройки ────────────────────────────────────────────────────────────────
BOT_TOKEN = 'BOT_TOKEN'          # Токен от @BotFather
REDDIT_CLIENT_ID = 'CLIENT_ID'        # client_id из reddit.com/prefs/apps
REDDIT_CLIENT_SECRET = 'CLIENT_SECRET'  # client_secret
REDDIT_USER_AGENT = 'RedditBot/1.0 by YourUsername'

# ─── Инициализация ─────────────────────────────────────────────────────────────
bot = telebot.TeleBot(BOT_TOKEN)

reddit = praw.Reddit(
    client_id=REDDIT_CLIENT_ID,
    client_secret=REDDIT_CLIENT_SECRET,
    user_agent=REDDIT_USER_AGENT,
)

# Хранение состояний: user_id -> {'subreddit': str, 'mode': str}
user_states = {}

MODES = {
    '🔥 Горячее': 'hot',
    '⭐ Лучшее': 'top',
    '🆕 Новое': 'new',
}

POST_LIMIT = 5  # сколько постов показывать за раз


def get_main_markup():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        types.KeyboardButton('🔍 Найти посты'),
        types.KeyboardButton('ℹ️ Помощь'),
    )
    return markup


def get_mode_markup():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    markup.add(
        types.KeyboardButton('🔥 Горячее'),
        types.KeyboardButton('⭐ Лучшее'),
        types.KeyboardButton('🆕 Новое'),
    )
    markup.add(types.KeyboardButton('🏠 Главное меню'))
    return markup


def fetch_posts(subreddit_name: str, mode: str) -> list[dict]:
    """Получает посты из сабреддита."""
    try:
        sub = reddit.subreddit(subreddit_name)
        if mode == 'hot':
            posts = sub.hot(limit=POST_LIMIT)
        elif mode == 'top':
            posts = sub.top(limit=POST_LIMIT, time_filter='all')
        else:
            posts = sub.new(limit=POST_LIMIT)

        result = []
        for p in posts:
            result.append({
                'title': p.title,
                'score': p.score,
                'url': f"https://reddit.com{p.permalink}",
                'author': str(p.author),
                'num_comments': p.num_comments,
            })
        return result
    except Exception as e:
        return []


def format_post(i: int, post: dict) -> str:
    return (
        f"*{i}. {post['title']}*\n"
        f"👍 {post['score']}  💬 {post['num_comments']}  👤 u/{post['author']}\n"
        f"[Открыть пост]({post['url']})"
    )


# ─── Хэндлеры ─────────────────────────────────────────────────────────────────

@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    uid = message.from_user.id
    user_states[uid] = {'subreddit': None, 'waiting_for_subreddit': False}
    name = message.from_user.first_name or 'Пользователь'
    text = (
        f"Привет, {name}! 👋\n\n"
        "Я *Reddit Bot* — нахожу топовые посты из любого сабреддита "
        "и присылаю их прямо сюда.\n\n"
        "Нажми *🔍 Найти посты*, чтобы начать!"
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown', reply_markup=get_main_markup())


@bot.message_handler(func=lambda m: m.text == '🔍 Найти посты')
def ask_subreddit(message):
    uid = message.from_user.id
    if uid not in user_states:
        user_states[uid] = {}
    user_states[uid]['waiting_for_subreddit'] = True
    bot.send_message(
        message.chat.id,
        "Введи название сабреддита (без r/):\nНапример: `python`, `programming`, `worldnews`",
        parse_mode='Markdown',
        reply_markup=types.ReplyKeyboardRemove()
    )


@bot.message_handler(func=lambda m: m.text == '🏠 Главное меню')
def go_home(message):
    bot.send_message(message.chat.id, "Главное меню:", reply_markup=get_main_markup())


@bot.message_handler(func=lambda m: m.text == 'ℹ️ Помощь')
def send_help(message):
    help_text = (
        "ℹ️ *Как пользоваться ботом:*\n\n"
        "1. Нажми *🔍 Найти посты*\n"
        "2. Введи название сабреддита (например, `python`)\n"
        "3. Выбери режим: горячее, лучшее или новое\n"
        "4. Получи топ-5 постов!\n\n"
        "Подпроект выполнен по туториалу:\n"
        "https://youtu.be/krTUf7BpTc0"
    )
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown', reply_markup=get_main_markup())


@bot.message_handler(func=lambda m: m.text in MODES)
def handle_mode(message):
    uid = message.from_user.id
    state = user_states.get(uid, {})
    subreddit = state.get('subreddit')

    if not subreddit:
        bot.send_message(message.chat.id, "Сначала введи название сабреддита через *🔍 Найти посты*.", parse_mode='Markdown', reply_markup=get_main_markup())
        return

    mode = MODES[message.text]
    mode_label = {'hot': 'горячее', 'top': 'лучшее', 'new': 'новое'}[mode]

    bot.send_message(message.chat.id, f"⏳ Загружаю {mode_label} из r/{subreddit}...")

    posts = fetch_posts(subreddit, mode)

    if not posts:
        bot.send_message(
            message.chat.id,
            f"❌ Не удалось загрузить посты из *r/{subreddit}*.\nПроверь название сабреддита.",
            parse_mode='Markdown',
            reply_markup=get_mode_markup()
        )
        return

    header = f"📋 *Топ-{len(posts)} · r/{subreddit} · {message.text}*\n{'─' * 30}"
    bot.send_message(message.chat.id, header, parse_mode='Markdown')

    for i, post in enumerate(posts, 1):
        bot.send_message(
            message.chat.id,
            format_post(i, post),
            parse_mode='Markdown',
            disable_web_page_preview=True
        )

    bot.send_message(message.chat.id, "Выбери режим или вернись в меню:", reply_markup=get_mode_markup())


@bot.message_handler(func=lambda m: True)
def handle_text(message):
    uid = message.from_user.id
    state = user_states.get(uid, {})

    if state.get('waiting_for_subreddit'):
        subreddit = message.text.strip().lstrip('r/').lstrip('/')
        if not subreddit:
            bot.send_message(message.chat.id, "Название не может быть пустым. Попробуй ещё раз:")
            return

        user_states[uid]['subreddit'] = subreddit
        user_states[uid]['waiting_for_subreddit'] = False

        bot.send_message(
            message.chat.id,
            f"Отлично! Ищем в *r/{subreddit}*.\nВыбери режим:",
            parse_mode='Markdown',
            reply_markup=get_mode_markup()
        )
    else:
        bot.send_message(
            message.chat.id,
            "Используй кнопки ниже 👇",
            reply_markup=get_main_markup()
        )


if __name__ == '__main__':
    print("Reddit Bot запущен...")
    bot.infinity_polling()
