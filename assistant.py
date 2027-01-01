GREETINGS = [
    "Hey there friend! 🎮",
    "Hello buddy! 🚀",
    "Hi there player! ✨",
    "Welcome aboard! 👾"
]

class FriendlyAgent:
    def __init__(self):
        self.message_count = 0
        self.greeting_index = 0

    def clean_text(self, text):
        star = chr(42)
        hash_sym = chr(35)
        tick = chr(96)
        cleaned = text.replace(star, "").replace(hash_sym, "").replace(tick, "")
        lines = cleaned.split("\n")
        result_lines = []
        for line in lines:
            s = line.strip()
            if s.startswith("- "):
                line = s[2:]
            result_lines.append(line)
        return "\n".join(result_lines)

    def answer(self, prompt):
        q = prompt.lower()
        if "snake" in q:
            body = "Snake Mini is super fun! 🐍 You use arrow keys to steer the little snake and eat blue food dots. Try not to crash into walls or yourself!"
        elif "payback" in q or "invader" in q or "alien" in q:
            body = "Payback is an arcade space blaster! 🚀 You dodge alien attacks and press 5 or Enter to blast incoming invaders."
        elif "block" in q or "builder" in q or "3d" in q:
            body = "Mini 3D World lets you build! 🧱 You can place blocks with 5, change colors with 1, and smash blocks with 0."
        elif "calc" in q or "math" in q:
            body = "The calculator does quick math like adding or multiplying numbers! 🧮 Just give it simple numbers to solve."
        else:
            body = "This retro game arcade has cool mini games ready for action! 🕹️ You can steer snakes, blast alien waves, or craft 3D worlds."

        if self.message_count == 0:
            greeting = GREETINGS[self.greeting_index % len(GREETINGS)]
            self.greeting_index += 1
            reply = greeting + " " + body
        else:
            reply = body

        self.message_count += 1
        return self.clean_text(reply)

    def reset_chat(self):
        self.message_count = 0
