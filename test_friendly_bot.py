"""Unit tests for FriendlyBot conversational rules."""

import unittest
from friendly_bot import FriendlyBot, clean_plain_text


class TestFriendlyBot(unittest.TestCase):

    def test_greeting_only_on_first_message(self):
        bot = FriendlyBot()
        reply1 = bot.reply("Hello, how does code work?")
        self.assertTrue(any(sym in reply1 for sym in ["Hey", "Hello", "Hiya", "Welcome", "Awesome", "Glad"]))

        reply2 = bot.reply("Tell me about math")
        # Second reply must go straight to the answer without greeting
        self.assertFalse(reply2.startswith("Hey"))
        self.assertFalse(reply2.startswith("Hello"))
        self.assertFalse(reply2.startswith("Hiya"))
        self.assertFalse(reply2.startswith("Welcome"))
        self.assertFalse(reply2.startswith("Awesome"))
        self.assertFalse(reply2.startswith("Glad"))

        reply3 = bot.reply("Tell me about games")
        self.assertFalse(reply3.startswith("Hey"))
        self.assertFalse(reply3.startswith("Hello"))

    def test_greetings_change_between_sessions(self):
        bot1 = FriendlyBot()
        first_greet = bot1.greeting
        bot2 = FriendlyBot()
        second_greet = bot2.greeting
        self.assertNotEqual(first_greet, second_greet)

    def test_no_markdown_symbols(self):
        bot = FriendlyBot()
        for q in ["explain code", "math puzzle", "who founded Engineer AI", "tell me a story"]:
            resp = bot.reply(q)
            self.assertNotIn("*", resp, f"Markdown asterisk found in: {resp}")
            self.assertNotIn("#", resp, f"Markdown hash found in: {resp}")
            self.assertNotIn("`", resp, f"Markdown backtick found in: {resp}")
            self.assertFalse(resp.startswith("- "), f"Markdown bullet dash found in: {resp}")

    def test_has_emojis(self):
        bot = FriendlyBot()
        resp = bot.reply("explain games")
        # Check presence of high code-point emoji characters
        has_emoji = any(ord(char) > 0x1F000 for char in resp)
        self.assertTrue(has_emoji, "Response should contain friendly emojis")

    def test_clean_plain_text_strips_markdown(self):
        dirty = "# Big Title\n* Item one\n- Item two\n`code block` and **bold** text"
        cleaned = clean_plain_text(dirty)
        self.assertNotIn("#", cleaned)
        self.assertNotIn("*", cleaned)
        self.assertNotIn("`", cleaned)
        self.assertNotIn("- ", cleaned)


if __name__ == '__main__':
    unittest.main()
