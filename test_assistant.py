import unittest
from assistant import FriendlyAgent

class TestFriendlyAgent(unittest.TestCase):
    def test_first_message_has_greeting_and_emoji(self):
        agent = FriendlyAgent()
        res = agent.answer("Tell me about snake")
        self.assertTrue(len(res) > 0)
        self.assertNotIn(chr(42), res)
        self.assertNotIn(chr(35), res)
        self.assertNotIn(chr(96), res)
        self.assertTrue("🐍" in res or "🎮" in res)

    def test_subsequent_message_no_greeting(self):
        agent = FriendlyAgent()
        agent.answer("Hello first")
        res2 = agent.answer("How do I play payback?")
        self.assertNotIn("Hey there", res2)
        self.assertNotIn("Hello buddy", res2)
        self.assertNotIn("Hi there", res2)
        self.assertNotIn("Welcome aboard", res2)
        self.assertIn("Payback is an arcade space blaster", res2)
        self.assertNotIn(chr(42), res2)
        self.assertNotIn(chr(35), res2)

    def test_greeting_changes_on_new_chats(self):
        agent = FriendlyAgent()
        g1 = agent.answer("Hi")
        agent.reset_chat()
        g2 = agent.answer("Hi again")
        self.assertNotEqual(g1.split("!")[0], g2.split("!")[0])

    def test_clean_text_removes_markdown(self):
        agent = FriendlyAgent()
        sample = chr(35) + " Title with " + chr(42) + chr(42) + "bold" + chr(42) + chr(42) + " and " + chr(96) + "code" + chr(96)
        cleaned = agent.clean_text(sample)
        self.assertNotIn(chr(35), cleaned)
        self.assertNotIn(chr(42), cleaned)
        self.assertNotIn(chr(96), cleaned)

if __name__ == "__main__":
    unittest.main()
