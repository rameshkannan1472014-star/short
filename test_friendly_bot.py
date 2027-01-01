"""Unit tests for friendly plain-text bot."""
import unittest
from friendly_bot import FriendlyBot, clean_text, GREETINGS

class TestFriendlyBot(unittest.TestCase):
    def setUp(self):
        self.bot = FriendlyBot()

    def test_clean_text_removes_markdown(self):
        raw = "# Heading with *bold* and `code` and - bullet item"
        cleaned = clean_text(raw)
        self.assertNotIn("#", cleaned)
        self.assertNotIn("*", cleaned)
        self.assertNotIn("`", cleaned)
        self.assertFalse(cleaned.startswith("-"))

    def test_first_message_has_greeting_and_emoji(self):
        reply = self.bot.reply("chat1", "Hello there")
        has_greeting = any(reply.startswith(g) for g in GREETINGS)
        self.assertTrue(has_greeting, "First reply should include one of the varied greetings")
        self.assertTrue(any(char in reply for char in ["👋", "🌟", "😊", "✨", "🎉", "🎈"]))

    def test_first_greeting_changes(self):
        bot = FriendlyBot()
        g1 = bot.reply("c1", "hi").split("!")[0]
        g2 = bot.reply("c2", "hi").split("!")[0]
        # Run multiple pairs to ensure greetings vary
        greetings_seen = set()
        for i in range(10):
            r = bot.reply(f"c_{i}", "hi")
            for g in GREETINGS:
                if r.startswith(g):
                    greetings_seen.add(g)
        self.assertGreater(len(greetings_seen), 1, "Greetings should vary across first messages")

    def test_later_messages_go_straight_to_answer(self):
        first = self.bot.reply("chat_seq", "hi")
        second = self.bot.reply("chat_seq", "tell me about snake")
        for g in GREETINGS:
            self.assertFalse(second.startswith(g), "Later replies must not start with greeting")
        self.assertIn("Snake Mini", second)
        self.assertIn("🐍", second)

    def test_no_markdown_symbols_in_any_replies(self):
        queries = ["snake", "payback", "block builder", "arcade", "calculator", "help", "random"]
        for q in queries:
            res = self.bot.reply("chat_clean", q)
            for forbidden in ["*", "#", "`", "-"]:
                self.assertNotIn(forbidden, res, f"Forbidden markdown char '{forbidden}' found in reply")

if __name__ == "__main__":
    unittest.main()
