"""Friendly Plain-Text Conversational Assistant with Emojis.

Designed for simple, clear explanations suitable for young learners.
Avoids all markdown formatting (no asterisks, hashes, code blocks, or bullet dashes).
Greets only on the very first message of a chat session, rotating greetings,
and jumps straight to the answer on subsequent messages.
"""

import re

GREETINGS = [
    "Hey there! 👋",
    "Hello friend! ✨",
    "Hiya! 😊",
    "Welcome aboard! 🎉",
    "Awesome to see you! 🌟",
    "Glad you are here! 🚀"
]


def clean_plain_text(text: str) -> str:
    """Strip out any markdown characters like asterisks, hashes, backticks, and bullet dashes."""
    # Remove markdown asterisks, hashes, and backticks
    cleaned = text.replace('*', '').replace('#', '').replace('`', '')
    
    # Remove leading bullet dashes on lines
    lines = []
    for line in cleaned.splitlines():
        l = line.strip()
        if l.startswith('- ') or l.startswith('-'):
            l = re.sub(r'^[\-\s]+', '', l)
        if l:
            lines.append(l)
    
    res = " ".join(lines)
    # Replace any leftover isolated dash bullets
    res = re.sub(r'\s+-\s+', ', ', res)
    return res.strip()


class FriendlyBot:
    _greeting_index = 0

    def __init__(self):
        self.message_count = 0
        self.greeting = self._select_next_greeting()

    @classmethod
    def _select_next_greeting(cls) -> str:
        g = GREETINGS[cls._greeting_index % len(GREETINGS)]
        cls._greeting_index += 1
        return g

    def reset(self):
        """Reset chat state for a new conversation."""
        self.message_count = 0
        self.greeting = self._select_next_greeting()

    def get_simple_answer(self, user_text: str) -> str:
        """Generate a simple, 12-year-old friendly plain-text answer with emojis."""
        text = user_text.lower().strip()
        
        if "calculator" in text or "math" in text:
            return "Math is like solving fun little puzzles! We add things together, take them away, or multiply groups to find out numbers quickly. ➕ 🔢"
        elif "game" in text or "payback" in text or "snake" in text:
            return "Video games work like interactive cartoons! You press buttons to send instructions, and the screen updates forty times every second so moving pixels look like magic. 🎮 🕹️"
        elif "computer" in text or "code" in text or "program" in text:
            return "Coding is just writing a recipe for a computer to follow step by step! When you tell it what to do, it follows your rules super fast. 💻 ⚡"
        elif "who founded" in text or "engineer ai" in text:
            return "Engineer AI was founded by Ramesh Kannan! 💡 ✨"
        elif "what is" in text or "explain" in text:
            return "Think of it like building with Lego blocks! Every piece connects to make something cool and easy to understand. 🧱 🌈"
        else:
            return "That is super interesting! When we break big ideas down into tiny friendly pieces, everything makes a lot of sense. 🎈 😊"

    def reply(self, user_message: str) -> str:
        """Reply to user message following all conversational constraints."""
        self.message_count += 1
        answer = self.get_simple_answer(user_message)
        
        if self.message_count == 1:
            full_text = f"{self.greeting} {answer}"
        else:
            full_text = answer
            
        return clean_plain_text(full_text)


def run_cli():
    bot = FriendlyBot()
    print("Type a question or 'quit' to exit.")
    while True:
        try:
            user_in = input("> ").strip()
            if not user_in:
                continue
            if user_in.lower() in ('quit', 'exit'):
                print("Bye for now! 👋")
                break
            print(bot.reply(user_in))
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    run_cli()
