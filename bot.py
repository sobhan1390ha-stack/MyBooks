import os
import random
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask
import threading

# ⚠️ توکن ربات جدید (504 Bot) را اینجا بگذارید
TOKEN = '9173711512:AAHOJtvo2HxTGsv9TFE_vWT-rQkMdi5Q1Z0'
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

@app.route('/')
def home():
    return "504 Words Bot is running!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# ==========================================================
# 📚 داده‌های کتاب 504 (درس ۱ کامل - بقیه درس‌ها اضافه می‌شود)
# ==========================================================
LESSONS = {
    1: {
        "title": "Lesson 1",
        "words": [
            {
                "word": "abandon",
                "meaning": "رها کردن / ترک کردن",
                "sentences": [
                    "He had to abandon his broken car on the road.",
                    "They will abandon the old house next week.",
                    "Never abandon your dreams."
                ]
            },
            {
                "word": "ability",
                "meaning": "توانایی",
                "sentences": [
                    "She has the ability to sing very well.",
                    "He showed his ability in math class.",
                    "Everyone has the ability to learn new things."
                ]
            },
            {
                "word": "abroad",
                "meaning": "خارج از کشور",
                "sentences": [
                    "My brother went abroad to study medicine.",
                    "They love to travel abroad every summer.",
                    "She works abroad in a big company."
                ]
            },
            {
                "word": "absent",
                "meaning": "غایب",
                "sentences": [
                    "Tom was absent from school today.",
                    "Why were you absent from work yesterday?",
                    "He is often absent on Mondays."
                ]
            },
            {
                "word": "absorb",
                "meaning": "جذب کردن / فرا گرفتن",
                "sentences": [
                    "A sponge can absorb water quickly.",
                    "Plants absorb sunlight to grow.",
                    "It is hard to absorb so much information at once."
                ]
            },
            {
                "word": "abstract",
                "meaning": "انتزاعی / خلاصه",
                "sentences": [
                    "Love is an abstract idea.",
                    "The modern painting is very abstract.",
                    "He wrote a short abstract for his article."
                ]
            },
            {
                "word": "abundant",
                "meaning": "فراوان / زیاد",
                "sentences": [
                    "Apples are abundant in autumn.",
                    "The country has abundant oil and gas.",
                    "Fresh water is not abundant everywhere."
                ]
            },
            {
                "word": "abuse",
                "meaning": "سوءاستفاده کردن / بدرفتاری",
                "sentences": [
                    "Do not abuse your power.",
                    "People should never abuse animals.",
                    "Drug abuse is a very dangerous problem."
                ]
            },
            {
                "word": "academy",
                "meaning": "آکادمی / فرهنگستان",
                "sentences": [
                    "She studies at a music academy.",
                    "The police academy trains new officers.",
                    "He joined a football academy last year."
                ]
            },
            {
                "word": "accelerate",
                "meaning": "تسریع کردن / سرعت گرفتن",
                "sentences": [
                    "The car began to accelerate on the highway.",
                    "Press this button to accelerate the machine.",
                    "Good food can accelerate your growth."
                ]
            },
            {
                "word": "accent",
                "meaning": "لهجه / تلفظ",
                "sentences": [
                    "He speaks English with a French accent.",
                    "Her accent is very easy to understand.",
                    "Can you hear his local accent?"
                ]
            },
            {
                "word": "accept",
                "meaning": "پذیرفتن / قبول کردن",
                "sentences": [
                    "I accept your kind invitation.",
                    "Please accept this small gift.",
                    "She decided to accept the new job."
                ]
            }
        ],
        "reading": {
            "text": (
                "Last year, Mark had the *ability* to go *abroad* for a new job. "
                "He did not want to *abandon* his studies, so he joined a special *academy* first. "
                "On the first day, he was not *absent*. "
                "The teacher spoke with a strong *accent*, but Mark tried to *absorb* every word. "
                "The school had *abundant* books and resources to *accelerate* his learning. "
                "Even though grammar seemed *abstract* at first, he learned not to *abuse* his free time. "
                "Finally, he decided to *accept* the challenge and work hard."
            ),
            "questions": [
                ("Where did Mark want to go?", "He wanted to go abroad."),
                ("What kind of school did Mark join?", "He joined a special academy."),
                ("Was Mark absent on the first day?", "No, he was not absent."),
                ("What did Mark try to absorb?", "He tried to absorb every word.")
            ]
        },
        "quiz": [
            {"q": "What does 'abandon' mean?", "options": ["keep safe", "leave behind", "buy again", "clean well"], "ans": 1},
            {"q": "She has the ___ to sing well.", "options": ["ability", "accent", "abuse", "absent"], "ans": 0},
            {"q": "My brother went ___ to study medicine.", "options": ["absent", "abroad", "abstract", "abundant"], "ans": 1},
            {"q": "Tom was ___ from school today.", "options": ["abundant", "accelerate", "absent", "accept"], "ans": 2},
            {"q": "A sponge can ___ water quickly.", "options": ["abuse", "abandon", "absorb", "accent"], "ans": 2},
            {"q": "Love is an ___ idea.", "options": ["abstract", "abundant", "academy", "ability"], "ans": 0},
            {"q": "The country has ___ oil and gas.", "options": ["absent", "abundant", "abstract", "abuse"], "ans": 1},
            {"q": "Do not ___ your power.", "options": ["accept", "absorb", "accelerate", "abuse"], "ans": 3},
            {"q": "She studies at a music ___.", "options": ["accent", "academy", "ability", "abroad"], "ans": 1},
            {"q": "Press this button to ___ the machine.", "options": ["abandon", "accelerate", "absent", "accept"], "ans": 1},
            {"q": "He speaks English with a French ___.", "options": ["accent", "ability", "abstract", "abundant"], "ans": 0},
            {"q": "Please ___ this small gift.", "options": ["abuse", "abandon", "accept", "absorb"], "ans": 2},
        ]
    }
    # درس‌های ۲ تا ۴۲ به همین شکل اینجا اضافه می‌شوند
}

# ==========================================================
# 🧠 وضعیت کاربران
# ==========================================================
user_state = {}
comp_state = {}

# ==========================================================
# 🎛 منوها (دکمه‌های شیشه‌ای)
# ==========================================================
def main_menu():
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📚 شروع یادگیری (Lessons)", callback_data="lessons_menu"),
        InlineKeyboardButton("🏆 آزمون جامع (Final Test)", callback_data="comp_start")
    )
    kb.add(
        InlineKeyboardButton("ℹ️ راهنما (Help)", callback_data="help_msg")
    )
    return kb

def lessons_menu():
    kb = InlineKeyboardMarkup(row_width=4)
    buttons = []
    for ch in sorted(LESSONS.keys()):
        buttons.append(InlineKeyboardButton(f"درس {ch}", callback_data=f"L_{ch}"))
    # اگر درس بیشتری اضافه شد، اینجا خودکار دکمه‌ها ساخته می‌شوند
    for i in range(0, len(buttons), 4):
        kb.add(*buttons[i:i+4])
    kb.add(InlineKeyboardButton("🔙 بازگشت", callback_data="back_main"))
    return kb

def lesson_menu(ch):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("📖 لغات و جملات (Words)", callback_data=f"W_{ch}_0"),
        InlineKeyboardButton("📝 متن و سوالات (Reading)", callback_data=f"R_{ch}")
    )
    kb.add(
        InlineKeyboardButton("🎯 آزمون درس (Quiz)", callback_data=f"Q_{ch}_start"),
    )
    kb.add(
        InlineKeyboardButton("🔙 بازگشت به درس‌ها", callback_data="lessons_menu")
    )
    return kb

def word_menu(ch, idx):
    kb = InlineKeyboardMarkup(row_width=3)
    kb.add(
        InlineKeyboardButton("⬅️ قبلی", callback_data=f"W_{ch}_{max(0, idx-1)}"),
        InlineKeyboardButton(f"{idx+1}/{len(LESSONS[ch]['words'])}", callback_data="noop"),
        InlineKeyboardButton("➡️ بعدی", callback_data=f"W_{ch}_{min(len(LESSONS[ch]['words'])-1, idx+1)}")
    )
    kb.add(
        InlineKeyboardButton("🔙 منوی درس", callback_data=f"L_{ch}")
    )
    return kb

# ==========================================================
# 📌 هندلرها
# ==========================================================
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(
        message,
        "سلام! 👋\n"
        "به ربات یادگیری ۵۰۴ لغت ضروری خوش اومدی.\n"
        "روش یادگیری: هر درس ۱۲ لغت دارد؛ هر لغت با ۳ جمله ساده انگلیسی، متن داستانی شامل همه لغات، و آزمون تعاملی.\n\n"
        "یک گزینه را انتخاب کن:",
        reply_markup=main_menu()
    )

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    data = call.data
    chat_id = call.message.chat.id
    msg_id = call.message.message_id

    if data == "noop":
        bot.answer_callback_query(call.id)
        return

    if data == "back_main":
        bot.edit_message_text("منوی اصلی:", chat_id=chat_id, message_id=msg_id, reply_markup=main_menu())
        return

    if data == "help_msg":
        bot.edit_message_text(
            "📚 راهنمای ربات 504:\n\n"
            "1️⃣ روی «شروع یادگیری» بزن.\n"
            "2️⃣ یک درس را انتخاب کن.\n"
            "3️⃣ «لغات و جملات»: هر لغت را با ۳ جمله ساده انگلیسی می‌بینی.\n"
            "4️⃣ «متن و سوالات»: یک متن کوتاه شامل همه ۱۲ لغت + سوالات درک مطلب.\n"
            "5️⃣ «آزمون درس»: سوالات چهارگزینه‌ای تعاملی با بازخورد فوری.\n"
            "6️⃣ «آزمون جامع»: سوالات از همه درس‌های اضافه‌شده.\n\n"
            "موفق باشی! 🌟",
            chat_id=chat_id, message_id=msg_id, reply_markup=main_menu()
        )
        bot.answer_callback_query(call.id)
        return

    if data == "lessons_menu":
        bot.edit_message_text("یک درس را انتخاب کن:", chat_id=chat_id, message_id=msg_id, reply_markup=lessons_menu())
        bot.answer_callback_query(call.id)
        return

    if data.startswith("L_"):
        ch = int(data.split("_")[1])
        if ch not in LESSONS:
            bot.answer_callback_query(call.id, "این درس هنوز اضافه نشده.")
            return
        bot.edit_message_text(
            f"📘 {LESSONS[ch]['title']} — یکی از بخش‌ها را انتخاب کن:",
            chat_id=chat_id, message_id=msg_id, reply_markup=lesson_menu(ch)
        )
        bot.answer_callback_query(call.id)
        return

    # نمایش لغت و ۳ جمله
    if data.startswith("W_"):
        parts = data.split("_")
        ch = int(parts[1])
        idx = int(parts[2])
        item = LESSONS[ch]["words"][idx]
        text = (
            f"🔹 *لغت {idx+1} از ۱۲:* *{item['word']}*\n"
            f"🇮🇷 معنی: {item['meaning']}\n\n"
            f"📝 *۳ جمله ساده انگلیسی:*\n"
            f"1. {item['sentences'][0]}\n"
            f"2. {item['sentences'][1]}\n"
            f"3. {item['sentences'][2]}"
        )
        bot.edit_message_text(text, chat_id=chat_id, message_id=msg_id, parse_mode='Markdown', reply_markup=word_menu(ch, idx))
        bot.answer_callback_query(call.id)
        return

    # متن و سوالات درک مطلب
    if data.startswith("R_"):
        ch = int(data.split("_")[1])
        rd = LESSONS[ch]["reading"]
        text = f"📝 *Reading Text — {LESSONS[ch]['title']}:*\n\n{rd['text']}\n\n"
        text += "❓ *Questions:*\n"
        for i, (q, a) in enumerate(rd["questions"], 1):
            text += f"{i}. {q}\n✅ {a}\n"
        bot.send_message(chat_id, text, parse_mode='Markdown')
        bot.answer_callback_query(call.id)
        return

    # شروع آزمون درس
    if data.startswith("Q_") and data.endswith("_start"):
        ch = int(data.split("_")[1])
        user_state[chat_id] = {"ch": ch, "idx": 0, "score": 0}
        ask_lesson_quiz(chat_id, msg_id, ch)
        bot.answer_callback_query(call.id)
        return

    # پاسخ آزمون درس
    if data.startswith("QA_"):
        parts = data.split("_")
        chosen = int(parts[1])
        state = user_state.get(chat_id)
        if not state:
            return
        ch = state["ch"]
        idx = state["idx"]
        q = LESSONS[ch]["quiz"][idx]

        if chosen == q["ans"]:
            state["score"] += 1
            fb = f"✅ درست! ({q['options'][q['ans']]})"
        else:
            fb = f"❌ اشتباه! جواب صحیح: {q['options'][q['ans']]}"

        state["idx"] += 1
        if state["idx"] < len(LESSONS[ch]["quiz"]):
            bot.edit_message_text(f"{fb}\n\n➡️ سوال بعدی...", chat_id=chat_id, message_id=msg_id)
            ask_lesson_quiz(chat_id, None, ch)
        else:
            score = state["score"]
            total = len(LESSONS[ch]["quiz"])
            bot.edit_message_text(
                f"{fb}\n\n🎉 آزمون درس تمام شد!\nامتیاز: {score} از {total}",
                chat_id=chat_id, message_id=msg_id
            )
            del user_state[chat_id]
        bot.answer_callback_query(call.id)
        return

    # آزمون جامع
    if data == "comp_start":
        all_q = []
        for ch in sorted(LESSONS.keys()):
            for q in LESSONS[ch]["quiz"]:
                item = q.copy()
                item["ch"] = ch
                all_q.append(item)
        if not all_q:
            bot.answer_callback_query(call.id, "هنوز سوالی اضافه نشده.")
            return
        comp_state[chat_id] = {"idx": 0, "score": 0, "questions": all_q}
        ask_comp_quiz(chat_id, msg_id)
        bot.answer_callback_query(call.id)
        return

    if data.startswith("CA_"):
        chosen = int(data.split("_")[1])
        state = comp_state.get(chat_id)
        if not state:
            return
        q = state["questions"][state["idx"]]

        if chosen == q["ans"]:
            state["score"] += 1
            fb = f"✅ درست!"
        else:
            fb = f"❌ اشتباه! جواب صحیح: {q['options'][q['ans']]}"

        state["idx"] += 1
        if state["idx"] < len(state["questions"]):
            bot.edit_message_text(f"{fb}\n\n➡️ سوال بعدی...", chat_id=chat_id, message_id=msg_id)
            ask_comp_quiz(chat_id, None)
        else:
            score = state["score"]
            total = len(state["questions"])
            bot.edit_message_text(
                f"{fb}\n\n🏆 آزمون جامع تمام شد!\nامتیاز نهایی: {score} از {total}",
                chat_id=chat_id, message_id=msg_id
            )
            del comp_state[chat_id]
        bot.answer_callback_query(call.id)
        return

def ask_lesson_quiz(chat_id, edit_msg_id, ch):
    state = user_state.get(chat_id)
    if not state:
        return
    idx = state["idx"]
    q = LESSONS[ch]["quiz"][idx]
    kb = InlineKeyboardMarkup(row_width=2)
    for i, opt in enumerate(q["options"]):
        kb.add(InlineKeyboardButton(opt, callback_data=f"QA_{i}"))
    text = f"🎯 {LESSONS[ch]['title']} — سوال {idx+1} از {len(LESSONS[ch]['quiz'])}\n\n{q['q']}"
    if edit_msg_id:
        bot.edit_message_text(text, chat_id=chat_id, message_id=edit_msg_id, reply_markup=kb)
    else:
        bot.send_message(chat_id, text, reply_markup=kb)

def ask_comp_quiz(chat_id, edit_msg_id):
    state = comp_state.get(chat_id)
    if not state:
        return
    idx = state["idx"]
    q = state["questions"][idx]
    kb = InlineKeyboardMarkup(row_width=2)
    for i, opt in enumerate(q["options"]):
        kb.add(InlineKeyboardButton(opt, callback_data=f"CA_{i}"))
    text = f"🏆 آزمون جامع — سوال {idx+1} از {len(state['questions'])}\n\n{q['q']}"
    if edit_msg_id:
        bot.edit_message_text(text, chat_id=chat_id, message_id=edit_msg_id, reply_markup=kb)
    else:
        bot.send_message(chat_id, text, reply_markup=kb)

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    print("✅ ربات 504 لغت روشن شد!")
    bot.infinity_polling()
