import os
import time
import requests

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text, keyboard=None):
    data = {"chat_id": chat_id, "text": text}
    if keyboard:
        data["reply_markup"] = keyboard
    requests.post(API + "sendMessage", json=data, timeout=30)

def main():
    offset = 0
    print("BOTERA is running")

    while True:
        try:
            response = requests.get(
                API + "getUpdates",
                params={"offset": offset, "timeout": 25},
                timeout=30
            ).json()

            for update in response.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat = message.get("chat", {})
                chat_id = chat.get("id")
                text = message.get("text", "")

                if not chat_id:
                    continue

                if text == "/start":
                    keyboard = {
                        "keyboard": [
                            [{"text": "🛍️ عرض المنتجات"}],
                            [{"text": "📦 طلب منتج"}],
                            [{"text": "☎️ تواصل معنا"}]
                        ],
                        "resize_keyboard": True
                    }
                    send_message(
                        chat_id,
                        "أهلاً بك في BOTERA Business!\nاختار الخدمة اللي محتاجها.",
                        keyboard
                    )

                elif text == "🛍️ عرض المنتجات":
                    send_message(chat_id, "قائمة المنتجات هتتضاف من لوحة التاجر قريباً.")

                elif text == "📦 طلب منتج":
                    send_message(chat_id, "اكتب اسم المنتج اللي عايز تطلبه.")

                elif text == "☎️ تواصل معنا":
                    send_message(chat_id, "أهلاً بك! اكتب رسالتك هنا.")

                else:
                    send_message(chat_id, "وصلت رسالتك بنجاح ✅")

        except Exception as error:
            print("Connection issue:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
