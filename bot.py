import os
import telebot

# ===============================
# 1️⃣ CONFIGURATION
# ===============================

TOKEN = os.environ.get("TOKEN")  # On récupère le token depuis Render
bot = telebot.TeleBot(TOKEN)

# ID des groupes
GROUP_MAIN_ID = -1003340668552       # Groupe principal (admin)
GROUP_FEEDBACK_ID = -1003455172179   # Groupe de feedback (utilisateurs)

# Ton ID Telegram (seul admin)
ADMIN_ID = 6451904272

# ===============================
# 2️⃣ FONCTION DE VERIFICATION ADMIN
# ===============================
def is_admin(user_id):
    return user_id == ADMIN_ID

# ===============================
# 3️⃣ FONCTION DE MESSAGES STYLÉS
# ===============================
def reply_cool_admin(message, type_content):
    texts = {
        "text": "🟩 [ROOT-ACCESS//VALID] 🟩\n> Command uploaded to MAIN GRID.\n> Status: EXECUTED ✓\n> Firewall: BYPASSED",
        "photo": "🟩 [DATA-PAYLOAD // ACCEPTED] 🟩\n> Image injected into MAIN SERVER.\n> Protocol: GREEN-LIGHT\n> Trace: CLEAN ✔",
        "video": "🟩 [STREAM-UPLINK ACTIVE] 🟩\n> Video transferred to CORE NODE.\n> Signal integrity: 100%\n> Root privileges: CONFIRMED",
        "document": "🟩 [FILE-INJECTION SUCCESS] 🟩\n> Payload deployed to MAIN CHANNEL.\n> Security level: OVERRIDDEN\n> Root-key: ✔ MATCHED"
    }
    bot.reply_to(message, texts[type_content])

def reply_cool_user(message, type_content):
    texts = {
        "photo": "🟥 [UNAUTHORIZED PAYLOAD DETECTED] 🟥\n> Access Level: LOW ❌\n> Redirecting data to FEEDBACK ZONE…\n> Transfer: COMPLETE ✓",
        "video": "🟥 [UNAUTHORIZED PAYLOAD DETECTED] 🟥\n> Access Level: LOW ❌\n> Redirecting data to FEEDBACK ZONE…\n> Transfer: COMPLETE ✓",
        "document": "🟥 [UNAUTHORIZED PAYLOAD DETECTED] 🟥\n> Access Level: LOW ❌\n> Redirecting data to FEEDBACK ZONE…\n> Transfer: COMPLETE ✓"
    }
    bot.reply_to(message, texts[type_content])

# ===============================
# 4️⃣ GESTION DES MESSAGES
# ===============================

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if is_admin(message.from_user.id):
        bot.send_message(GROUP_MAIN_ID, message.text)
        reply_cool_admin(message, "text")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    if is_admin(message.from_user.id):
        bot.forward_message(GROUP_MAIN_ID, message.chat.id, message.message_id)
        reply_cool_admin(message, "photo")
    else:
        bot.forward_message(GROUP_FEEDBACK_ID, message.chat.id, message.message_id)
        reply_cool_user(message, "photo")

@bot.message_handler(content_types=['video'])
def handle_video(message):
    if is_admin(message.from_user.id):
        bot.forward_message(GROUP_MAIN_ID, message.chat.id, message.message_id)
        reply_cool_admin(message, "video")
    else:
        bot.forward_message(GROUP_FEEDBACK_ID, message.chat.id, message.message_id)
        reply_cool_user(message, "video")

@bot.message_handler(content_types=['document'])
def handle_document(message):
    file_name = message.document.file_name.lower()
    if file_name.endswith((".jpg", ".jpeg", ".png", ".mp4", ".mov", ".avi")):
        if is_admin(message.from_user.id):
            bot.forward_message(GROUP_MAIN_ID, message.chat.id, message.message_id)
            reply_cool_admin(message, "document")
        else:
            bot.forward_message(GROUP_FEEDBACK_ID, message.chat.id, message.message_id)
            reply_cool_user(message, "document")

# ===============================
# 5️⃣ LANCEMENT DU BOT
# ===============================
bot.infinity_polling()