import re

GREETINGS = [
    "Hey there! 👋",
    "Hi friend! 😊",
    "Hello! 🎮",
    "Welcome in! ✨",
    "Howdy! 🌟",
    "Great to see you! 🎉"
]

def clean_text(text):
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = text.replace('`', '')
    text = text.replace('*', '')
    text = text.replace('#', '')
    text = re.sub(r'^[ \t]*-[ \t]+', '', text, flags=re.MULTILINE)
    return text.strip()

class FriendlyChatSession:
    _greeting_counter = 0

    def __init__(self):
        self.has_greeted = False

    def get_greeting(self):
        greet = GREETINGS[FriendlyChatSession._greeting_counter % len(GREETINGS)]
        FriendlyChatSession._greeting_counter += 1
        return greet

    def answer(self, prompt):
        q = (prompt or '').strip().lower()
        if 'snake' in q:
            ans = "In Snake Mini, use the arrow keys to turn and eat the blue dots. Do not bump into walls or your own tail! 🐍"
        elif 'payback' in q or 'invader' in q or 'shoot' in q:
            ans = "In Payback, slide left and right to dodge bombs, and press Enter to zap the alien ships before they land! 🚀"
        elif 'block' in q or 'builder' in q or 'world' in q:
            ans = "In Mini 3D World, walk with 2 and 8, turn with 4 and 6, and place blocks with 5 to make cool castles! 🧱"
        elif 'calc' in q or 'add' in q or 'math' in q:
            ans = "The calculator does simple math like adding, subtracting, multiplying, and dividing numbers easily! ➕"
        elif 'hello' in q or 'hi' in q:
            ans = "I am ready to help you play games or learn cool stuff! 🎈"
        else:
            ans = "You can explore all the mini games in the arcade menu and play them offline anytime on your phone! 🕹️"
        return clean_text(ans)

    def reply(self, prompt):
        ans = self.answer(prompt)
        if not self.has_greeted:
            self.has_greeted = True
            greet = self.get_greeting()
            return clean_text(greet + " " + ans)
        return clean_text(ans)

    def reset(self):
        self.has_greeted = False
