# Документация

Папка для размещения документации по практике в формате Markdown.

## Структура проекта

```
practice-MNS/
│   README.md                              # корневой readme: участники, задание, период
├── docs/
│   └── README.md                          # (этот файл) техническая документация
├── reports/                               # отчёты участников
│   ├── practice_report_template.docx      # шаблон отчёта
│   ├── README.md                          # список отчётов
│   ├── Дудченко Яна Игоревна.docx
│   └── Илюшина Ольга Родионовна.docx
├── site/                                  # статический веб-сайт
│   ├── index.html                         # главная страница
│   ├── about.html                         # о проекте
│   ├── members.html                       # участники
│   ├── journal.html                       # журнал работ
│   ├── resources.html                     # ресурсы
│   └── css/style.css                      # стили
└── subproject/                            # исходный код Reddit-бота
    ├── reddit_bot.py                      # основной файл бота
    ├── requirements.txt                   # зависимости
    └── README.md                          # инструкция
```

## Описание основного проекта

**«Moscow Never Sleeps»** — студенческий видеоподкаст Московского Политеха.
Команда снимает и монтирует видео о жизни университета: мероприятия, конкурсы, городские активности. Контент публикуется в вертикальном (Reels / Shorts) и горизонтальном (YouTube) форматах.

Участницы группы 251-335 выступали в ролях **оператора** и **видеомонтажёра**.

## Описание подпроекта

**Reddit Bot (Python)** — Telegram-бот, реализованный по туториалу
«Python: How To Make A Reddit Bot» (https://youtu.be/krTUf7BpTc0?si=keozWcW_kgAClxhP).

Бот принимает название сабреддита, запрашивает топовые посты через PRAW (Python Reddit API Wrapper) и отправляет их пользователю в Telegram.

## Технологический стек

| Технология | Назначение |
|---|---|
| Python 3.10+ | Язык разработки |
| PRAW | Reddit API |
| pyTelegramBotAPI | Telegram Bot API |
| HTML5 / CSS3 | Статический сайт |

## Как запустить бота

1. Перейдите в `subproject/`.
2. Установите зависимости: `pip install -r requirements.txt`
3. Создайте Reddit-приложение на https://www.reddit.com/prefs/apps
4. Получите Telegram-токен от @BotFather
5. Вставьте данные в `reddit_bot.py`
6. Запустите: `python reddit_bot.py`
