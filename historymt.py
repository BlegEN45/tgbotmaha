import telebot
from telebot import types

# Замените 'YOUR_BOT_TOKEN' на токен, который вы получите от @BotFather
BOT_TOKEN = '8696821517:AAFzhFZV-Fm4XJdG7dr9qqEvN6U-WT2iISM'

bot = telebot.TeleBot(BOT_TOKEN)

# База данных событий
events_db = {
    # Периоды
    '1725-1762': ['эпоха дворцовых переворотов'],
    '1725-1727': ['правление Екатерины I'],
    '1726-1730': ['деятельность Верховного тайного совета'],
    '1727-1730': ['правление Петра II'],
    '1730-1740': ['царствование Анны Иоанновны'],
    '1733-1735': ['война за Польское наследство'],
    '1735-1739': ['русско-турецкая война (Белградский мир)'],
    '1740-1741': ['царствование Ивана VI Антоновича'],
    '1741-1761': ['правление Елизаветы I Петровны'],
    '1741-1743': ['русско-шведская война (Абоский мир)'],
    '1757-1761': ['участие России в Семилетней войне'],
    '1761-1762': ['правление Петра III'],

    # Конкретные годы
    '1725': ['начало эпохи дворцовых переворотов', 'начало правления Екатерины I'],
    '1726': ['начало деятельности Верховного тайного совета'],
    '1727': ['правление Петра II', 'Кяхтинский трактат'],
    '1730': ['царствование Анны Иоанновны', 'отмена Указа о единонаследии'],
    '1731': ['учреждение Кабинета министров', 'добровольное вхождение в состав России Младшего казахского жуза'],
    '1733': ['начало войны за Польское наследство'],
    '1735': ['начало русско-турецкой войны'],
    '1739': ['окончание русско-турецкой войны (Белградский мир)'],
    '1740': ['царствование Ивана VI Антоновича'],
    '1741': ['правление Елизаветы I Петровны', 'начало русско-шведской войны'],
    '1743': ['окончание русско-шведской войны (Абоский мир)'],
    '1754': ['введение монополии дворян на винокурение', 'учреждение Дворянского заёмного банка',
             'генеральное межевание земель', 'отмена внутренних таможен'],
    '1755': ['учреждение Императорского Московского университета'],
    '1756': ['добровольное вхождение в состав России Горного Алтая'],
    '1757': ['учреждение Академии художеств в Санкт-Петербурге',
             'начало участия России в Семилетней войне', 'сражение у деревни Гросс-Егерсдорф'],
    '1758': ['битва у селения Цорндорф'],
    '1759': ['битва при деревне Кунерсдорф'],
    '1760': ['вступление русских войск в Берлин',
             'помещики получают право ссылать своих крестьян в Сибирь'],
    '1761': ['начало правления Петра III'],
    '1762': ['правление Петра III', 'Петербургский мирный договор', 'конец эпохи дворцовых переворотов']
}


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = """
📚 *Исторический бот России 1725-1762*

Отправьте мне год (например, 1755), и я расскажу, какие исторические события произошли в этот год!

Также вы можете указать период (например, 1725-1727).

/comands - показать все доступные годы
    """
    bot.reply_to(message, welcome_text, parse_mode='Markdown')


@bot.message_handler(commands=['commands'])
def show_commands(message):
    years = sorted(set([year for year in events_db.keys()]))
    text = "📅 *Доступные годы и периоды:*\n\n"
    for year in years:
        text += f"{year}\n"
    text += "\nПросто отправьте год или период!"
    bot.reply_to(message, text, parse_mode='Markdown')


@bot.message_handler(func=lambda message: message.text.isdigit() or '-' in message.text)
def handle_year(message):
    year_input = message.text.strip()

    # Проверяем, является ли ввод периодом (например, 1725-1727)
    if '-' in year_input and len(year_input.split('-')) == 2:
        period = year_input
        if period in events_db:
            events = events_db[period]
            response = f"📅 *Период {period}:*\n\n"
            for event in events:
                response += f"• {event}\n"
            bot.reply_to(message, response, parse_mode='Markdown')
        else:
            bot.reply_to(message, f"❌ Период {period} не найден в базе данных.\nДоступный диапазон: 1725-1762")
    else:
        # Проверяем конкретный год
        year = year_input
        if year in events_db:
            events = events_db[year]
            response = f"📅 *{year} год:*\n\n"
            for event in events:
                response += f"• {event}\n"
            bot.reply_to(message, response, parse_mode='Markdown')
        else:
            # Проверяем, попадает ли год в какие-либо периоды
            found_in_periods = []
            try:
                year_int = int(year)
                for period, events in events_db.items():
                    if '-' in period:
                        start, end = map(int, period.split('-'))
                        if start <= year_int <= end:
                            found_in_periods.append((period, events[0]))

                if found_in_periods:
                    response = f"📅 *{year} год попадает в периоды:*\n\n"
                    for period, event in found_in_periods:
                        response += f"• {period} - {event}\n"
                    response += "\n💡 Отправьте конкретный год или период для детальной информации!"
                    bot.reply_to(message, response, parse_mode='Markdown')
                else:
                    bot.reply_to(message,
                                 f"❌ Год {year} не найден в базе данных.\nДоступный диапазон: 1725-1762\n\n/comands - показать все доступные годы")
            except ValueError:
                bot.reply_to(message, "❌ Пожалуйста, введите корректный год (число от 1725 до 1762)")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message,
                 "🤔 Пожалуйста, отправьте год (например, 1755) или период (например, 1725-1727)\n\n/help - помощь")


# Запуск бота
print("Бот запущен...")
bot.infinity_polling()