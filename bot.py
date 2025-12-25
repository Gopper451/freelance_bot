import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# ===== НАСТРОЙКИ ДЛЯ RAILWAY =====
# Получаем токен из переменных окружения Railway
BOT_TOKEN = os.getenv("BOT_TOKEN", "8555480449:AAF8NPQ8_tDvlQZpgGC4BuaqsKnTfoxNUlc")
ADMIN_ID = int(os.getenv("ADMIN_ID", "7027594644"))

# ===== ИНИЦИАЛИЗАЦИЯ =====
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ===== БАЗА ДАННЫХ В ПАМЯТИ =====
users_db = {}
orders_db = {}
bids_db = {}


# ===== КЛАВИАТУРЫ =====
def get_main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Создать заказ"), KeyboardButton(text="🔎 Найти заказы")],
            [KeyboardButton(text="📋 Мои заказы"), KeyboardButton(text="💼 Мои заявки")],
            [KeyboardButton(text="💰 Баланс"), KeyboardButton(text="👤 Профиль")],
            [KeyboardButton(text="🆘 Помощь")]
        ],
        resize_keyboard=True
    )


def get_order_keyboard(order_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💼 Подать заявку", callback_data=f"bid_{order_id}")],
            [InlineKeyboardButton(text="👀 Подробнее", callback_data=f"view_{order_id}")]
        ]
    )


# ===== ОСНОВНЫЕ КОМАНДЫ =====

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    user_id = message.from_user.id

    if user_id not in users_db:
        users_db[user_id] = {
            "name": message.from_user.first_name,
            "username": message.from_user.username,
            "balance": 10000,
            "role": "both",
            "orders": [],
            "bids": []
        }

    await message.answer(
        f"🎉 <b>Добро пожаловать, {message.from_user.first_name}!</b>\n\n"
        f"💰 Стартовый баланс: <b>10 000 ₽</b>\n"
        f"🆔 Ваш ID: <code>{user_id}</code>\n\n"
        f"Я - бот для фрилансеров и заказчиков.\n"
        f"Используйте меню ниже:",
        parse_mode="HTML",
        reply_markup=get_main_menu()
    )


@dp.message(Command("help"))
async def help_cmd(message: types.Message):
    await help_button(message)


@dp.message(F.text == "🆘 Помощь")
async def help_button(message: types.Message):
    await message.answer(
        "🆘 <b>Помощь по фриланс-боту</b>\n\n"
        "📋 <b>Основные функции:</b>\n"
        "• <b>Создать заказ</b> - разместить задание для фрилансеров\n"
        "• <b>Найти заказы</b> - просмотреть доступные задания\n"
        "• <b>Мои заказы</b> - ваши созданные заказы\n"
        "• <b>Мои заявки</b> - ваши отклики на заказы\n"
        "• <b>Баланс</b> - проверить текущий баланс\n"
        "• <b>Профиль</b> - информация о вашем аккаунте\n\n"
        "🎯 <b>Как начать работу:</b>\n"
        "1. Нажмите 'Создать заказ' или 'Найти заказы'\n"
        "2. Следуйте инструкциям\n"
        "3. Используйте кнопки для навигации\n\n"
        "💬 <b>Поддержка:</b>\n"
        "По вопросам работы бота",
        parse_mode="HTML"
    )


# ... (остальной код из предыдущей версии simple_bot.py, но с небольшими изменениями)

# ===== ЗАПУСК БОТА ДЛЯ RAILWAY =====

async def main():
    # Настройка логирования для Railway
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    print("=" * 50)
    print("🚀 ФРИЛАНС-БОТ ЗАПУЩЕН НА RAILWAY")
    print("=" * 50)
    print(f"🤖 Бот токен: {BOT_TOKEN[:10]}...")
    print(f"👑 Админ ID: {ADMIN_ID}")
    print("=" * 50)

    try:
        # Для Railway важно удалить вебхук
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    except Exception as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    asyncio.run(main())