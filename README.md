[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.x-green.svg)](https://docs.aiogram.dev/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue.svg)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7.x-red.svg)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)](https://docs.docker.com/compose/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# Telegram Echo Bot with PostgreSQL, Redis, and Admin Tools

This project is a **Telegram Echo Bot** powered by `aiogram`, designed to demonstrate practical integration with a **relational database (PostgreSQL)** and **Redis**. The bot includes **user role management**, **language selection**, and **admin tools** for moderation and user analytics.

## Features

### Core Functionality

- **Echo replies**: Replies to all user messages.
- **User registration**: Automatically stores new users in the `users` table.
- **Activity tracking**: Tracks user interactions per day in the `activity` table.
- **Multilingual interface**: Allows users to set interface language (EN / RU).
- **Role-based behavior**: Distinguishes between regular users and admins.
- **Optional proxy**: HTTP/SOCKS proxy for Telegram API via `.env` (`PROXY_*`).

### Admin Features

- `/ban <@username|user_id>`: Ban a user.
- `/unban <@username|user_id>`: Unban a user.
- `/statistics`: View top active users.

## Tech Stack

- **Python 3.13** — Primary language of the project.
- **aiogram** – Fast and flexible Telegram bot framework for Python.
- **PostgreSQL** – Relational DB to persist users and their activity.
- **Redis** – FSM storage for aiogram.
- **pgAdmin** – Visual database management for PostgreSQL.
- **Docker** — Used to run infrastructure services like PostgreSQL, Redis, and pgAdmin.
- **aiohttp / aiohttp-socks** — Optional proxy support for the bot session.

## Running the Bot

> This project uses **Docker Compose** to run PostgreSQL, Redis, and pgAdmin.

1. Clone the repository:

```bash
git clone https://github.com/DigitalJacob/echo_bot_PostgreSQL.git
```
2. Move to the echo_bot_PostgreSQL folder:

```bash
cd echo_bot_PostgreSQL
```

3. Create **.env** file and copy the code from **.env.example** file into it.

```bash
cp .env.example .env
```

4. Fill in the file **.env** with real data (`BOT_TOKEN`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, etc.)

### Optional: Proxy
Proxy is disabled by default. To enable it, uncomment and fill these variables in `.env`:

```env
PROXY_TYPE=http
PROXY_IP=your_proxy_ip
PROXY_PORT=your_proxy_port
PROXY_LOGIN=your_proxy_login
PROXY_PASSWORD=your_proxy_password
```

Leave them commented (or omit `PROXY_IP`) to run without a proxy.
Use `PROXY_TYPE=socks5` for SOCKS (requires `aiohttp-socks` from requirements.txt).

5. Launch containers with Postgres, Redis, and pgAdmin with the command (You need docker and docker-compose installed on your local machine):

```bash
docker compose up -d
```

6. Create a virtual environment in the project root and activate it.

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

7. Install the required libraries in the virtual environment with `pip`:

```bash
pip install -r requirements.txt
```

8. Apply database migrations using the command:

```bash
python3 -m migrations.create_tables
```

9. Run main.py to launch the bot:

```bash
python3 main.py
```

## Bot Behavior

### Command `/start`:

- Adds user to users table if not existing.
- Records initial language.
- Assigns user or admin role.
- Logs activity in statistics.
- Displays localized `/help` message and `Menu`.

### Command `/help`:

- Shows user-friendly command summary (localized).
- Logs activity to statistics.

### Command `/lang`:

- Lets user choose interface language (EN/RU).
- Updates DB and button labels accordingly.

### Commands `/ban` and `/unban` (admin only):

- Bans/unbans by @username or user_id.
- Handles input validation.

## Notes

- User status is updated to `is_alive=false` if the bot is blocked.
- All roles and bans are DB-driven; no hardcoded access.
- Proxy is optional and controlled by `PROXY_IP` in .env.

## Feedback

Have ideas or issues? Open a GitHub Issue or contact the maintainer.

## License

This project is licensed under the **MIT License**.