import unittest
from friendly_chat import FriendlyChatSession, clean_text, GREETINGS

class TestFriendlyChat(unittest.TestCase):
    def test_clean_text_removes_markdown(self):
        sample = "# Heading\n* bold * with `code` and ```block```\n- item 1"
        cleaned = clean_text(sample)
        self.assertNotIn('#', cleaned)
        self.assertNotIn('*', cleaned)
        self.assertNotIn('`', cleaned)
        self.assertNotIn('- ', cleaned)

    def test_greeting_on_first_message_only(self):
        session = FriendlyChatSession()
        first_reply = session.reply("What is Snake Mini?")
        self.assertTrue(any(g.split()[0] in first_reply for g in GREETINGS))
        
        second_reply = session.reply("How about Payback?")
        for g in GREETINGS:
            self.assertFalse(second_reply.startswith(g))

    def test_greetings_change_between_sessions(self):
        s1 = FriendlyChatSession()
        s2 = FriendlyChatSession()
        r1 = s1.reply("hi")
        r2 = s2.reply("hi")
        self.assertNotEqual(r1.split('!')[0], r2.split('!')[0])

    def test_replies_contain_emojis(self):
        session = FriendlyChatSession()
        reply = session.reply("tell me about blocks")
        has_emoji = any(ord(char) > 10000 for char in reply)
        self.assertTrue(has_emoji)

    def test_no_markdown_in_replies(self):
        session = FriendlyChatSession()
        queries = ["snake", "payback", "block", "calc", "anything"]
        for q in queries:
            res = session.reply(q)
            self.assertNotIn('*', res)
            self.assertNotIn('#', res)
            self.assertNotIn('`', res)
            self.assertNotIn('- ', res)

if __name__ == '__main__':
    unittest.main()
