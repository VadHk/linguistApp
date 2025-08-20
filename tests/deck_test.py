import unittest
from app.models import Deck

class DeckTest(unittest.TestCase):
    def test_deck_create(self):
        deck = Deck()
        deck = deck.create(name='Test Deck', user_id=1)
        self.assertIsNotNone(deck, "Deck creation failed")
        self.assertEqual(deck.name, 'Test Deck', "Deck name does not match")
        self.assertEqual(deck.user_id, 1, "Deck user_id does not match")

    def test_deck_get(self):
        deck = Deck()
        deck.create(name='Test Deck', user_id=1)
        retrieved_deck = deck.get(1)
        self.assertIsNotNone(retrieved_deck, "Deck retrieval failed")
        if retrieved_deck is None:
            self.fail("Retrieved deck is None")
        self.assertEqual(retrieved_deck.id, 1, "Retrieved deck ID does not match")
        self.assertEqual(retrieved_deck.name, 'Test Deck', "Retrieved deck name does not match")

    def test_deck_update(self):
        deck = Deck()
        deck.create(name='Test Deck', user_id=1)
        updated_deck = deck.update(1, 'Updated Deck')
        self.assertIsNotNone(updated_deck, "Deck update failed")
        if updated_deck is None:
            self.fail("Updated deck is None")
        self.assertEqual(updated_deck.name, 'Updated Deck', "Updated deck name does not match")

    def test_deck_delete(self):
        deck = Deck()
        deck.create(name='Test Deck', user_id=1)
        deletion_result = deck.delete(1)
        self.assertTrue(deletion_result, "Deck deletion failed")
        retrieved_deck = deck.get(1)
        self.assertIsNone(retrieved_deck, "Deck was not deleted successfully")

if __name__ == "__main__":
    unittest.main()