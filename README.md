### Twitch Naruto Bot

Простий Twitch-бот на Python, який читає чат і відповідає,
якщо знаходить тригери (коли наруто, наруто буде). Є кулдаун (за замовчуванням 15 секунд), щоб бот не спамив.

### ВИМОГИ

- Python 3.10+
- Twitch акаунт для бота
- OAuth токен з правами:
  chat:read
  chat:edit

### ЛОКАЛЬНИЙ ЗАПУСК (WINDOWS)

1) Створити віртуальне середовище:

python -m venv .venv
.venv\Scripts\activate

2) Встановити залежності:

python -m pip install -r requirements.txt

3) Створити файл .env

Вставити:

TWITCH_TOKEN=oauth:ВАШ_ТОКЕН
TWITCH_NICK=bot_account_nick
TWITCH_CHANNEL=your_channel_nick
COOLDOWN_SECONDS=15

4) Запуск:

python main.py

Якщо все правильно, зʼявиться:
Logged in as <bot_nick>


### ПЕРЕВІРКА РОБОТИ

Стрім запускати НЕ потрібно.

1. Відкрити:
https://twitch.tv/your_channel_nick

2. У чаті написати:
коли Наруто?
або
Наруто буде сьогодні?

Бот відповість (з урахуванням кулдауну).


### ДЕПЛОЙ НА RAILWAY (24/7)

1) Запушити код у GitHub:

git add .
git commit -m "Initial bot version"
git push

2) Railway:

- Зайти на https://railway.app
- New Project → Deploy from GitHub repo
- Обрати репозиторій
- Додати Environment Variables:

TWITCH_TOKEN = oauth:ВАШ_ТОКЕН
TWITCH_NICK = bot_account_nick
TWITCH_CHANNEL = your_channel_nick
COOLDOWN_SECONDS = 120

Start Command:
python main.py

Після деплою в Logs має бути:
Logged in as ...


------------------------------------------------------------

### ЯК ОНОВЛЮВАТИ БОТА

Після змін у коді:

git add .
git commit -m "update bot"
git push

Railway автоматично зробить redeploy.