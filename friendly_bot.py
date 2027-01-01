"""Friendly plain text assistant for short games and tools."""
import re
import random

GREETINGS = [
    "Hey there! 👋",
    "Hi friend! 🌟",
    "Hello! 😊",
    "Hey! So glad you stopped by! ✨",
    "Hi! Nice to see you! 🎉"
]

REPO_INFO = {
    "payback": "Payback is a retro space shooter where you move left and right to blast invading aliens and protect your ship 🚀👾",
    "snake": "Snake Mini is a classic game where you eat blue food dots, grow longer, and try not to bump into walls or your own tail 🐍🍎",
    "mini block builder": "Mini Block Builder is a first person 3D toy world where you can walk around mountains, place colourful blocks, and explore 🧱🌍",
    "payback city": "Payback City lets you cruise around a town in a car and try fun city missions 🚗🏙️",
    "arcade": "The short games arcade collects retro games built to work smoothly right in your mobile browser even offline 🕹️📱",
    "calculator": "The calculator script helps you add, subtract, multiply, and divide numbers easily 🧮✨"
}

def clean_text(text):
    """Strip out markdown characters: asterisks, hashes, backticks, bullet dashes."""
    if not text:
        return ""
    text = text.replace("*", "")
    text = text.replace("#", "")
    text = text.replace("`", "")
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- ") or stripped.startswith("-"):
            stripped = stripped.lstrip("- ").strip()
        lines.append(stripped)
    result = " ".join([l for l in lines if l])
    result = re.sub(r"\s+", " ", result).strip()
    return result

class FriendlyBot:
    def __init__(self):
        self.chats = {}
        self.last_greeting_index = -1

    def get_greeting(self):
        available = [i for i in range(len(GREETINGS)) if i != self.last_greeting_index]
        chosen = random.choice(available)
        self.last_greeting_index = chosen
        return GREETINGS[chosen]

    def reply(self, chat_id, message):
        is_first = (chat_id not in self.chats or self.chats[chat_id] == 0)
        self.chats[chat_id] = self.chats.get(chat_id, 0) + 1

        msg_lower = (message or "").lower()
        body = ""

        if "payback city" in msg_lower:
            body = REPO_INFO["payback city"]
        elif "payback" in msg_lower or "invader" in msg_lower or "shooter" in msg_lower:
            body = REPO_INFO["payback"]
        elif "snake" in msg_lower:
            body = REPO_INFO["snake"]
        elif "block" in msg_lower or "world" in msg_lower or "3d" in msg_lower:
            body = REPO_INFO["mini block builder"]
        elif "arcade" in msg_lower or "game" in msg_lower:
            body = REPO_INFO["arcade"]
        elif "calculator" in msg_lower or "math" in msg_lower:
            body = REPO_INFO["calculator"]
        elif "who founded" in msg_lower or "creator" in msg_lower:
            body = "Engineer AI was founded by Ramesh Kannan 💡"
        elif "help" in msg_lower:
            body = "You can ask me about Payback, Snake, Block Builder, or the calculator and I will explain how they work 🎮"
        else:
            body = "I am your friendly arcade buddy ready to help you play and explore fun mini games anytime 🎈"

        body = clean_text(body)

        if is_first:
            greeting = self.get_greeting()
            return f"{greeting} {body}"
        else:
            return body

    def reset_chat(self, chat_id):
        if chat_id in self.chats:
            del self.chats[chat_id]

def main():
    bot = FriendlyBot()
    print("Friendly Bot is ready! Type 'quit' to exit.")
    session_id = "user_session"
    while True:
        try:
            user_input = input("You: ")
            if user_input.strip().lower() in ["quit", "exit"]:
                print("Goodbye! Have a super fun day! 👋")
                break
            answer = bot.reply(session_id, user_input)
            print(f"Bot: {answer}")
        except (KeyboardInterrupt, EOFError):
            break

if __name__ == "__main__":
    main()
