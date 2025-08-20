import unittest
from app.models.card import Card

class CardTest(unittest.TestCase):
    def test_card_create(self):
        card = Card()
        card = card.create(user_id=1, word='Test', translation='Тест', tip='Testing')
        self.assertIsNotNone(card, "Card creation failed")
        self.assertEqual(card.word, 'Test', "Card word does not match")
        self.assertEqual(card.translation, 'Тест', "Card translation does not match")
        self.assertEqual(card.tip, 'Testing', "Card tip does not match")

    def test_card_get(self):
        card = Card()
        card.create(user_id=1, word='Test', translation='Тест', tip='Testing')
        retrieved_card = card.get(1)
        self.assertIsNotNone(retrieved_card, "Card retrieval failed")
        if retrieved_card is None:
            self.fail("Retrieved card is None")
        self.assertEqual(retrieved_card.id, 1, "Retrieved card ID does not match")
        self.assertEqual(retrieved_card.word, 'Test', "Retrieved card word does not match")
        self.assertEqual(retrieved_card.translation, 'Тест', "Retrieved card translation does not match")
        self.assertEqual(retrieved_card.tip, 'Testing', "Retrieved card tip does not match")

    def test_card_update(self):
        card = Card()
        card.create(user_id=1, word='Test', translation='Тест', tip='Testing')
        updated_card = card.update(1, word='Updated', translation='Обновленный', tip='Обновление')
        self.assertIsNotNone(updated_card, "Card update failed")
        if updated_card is None:
            self.fail("Updated card is None")
        self.assertEqual(updated_card.word, 'Updated', "Updated card word does not match")
        self.assertEqual(updated_card.translation, 'Обновленный', "Updated card translation does not match")
        self.assertEqual(updated_card.tip, 'Обновление', "Updated card tip does not match")

    def test_card_delete(self):
        card = Card()
        card.create(user_id=1, word='Test', translation='Тест', tip='Testing')
        deletion_result = card.delete(1)
        self.assertTrue(deletion_result, "Card deletion failed")
        retrieved_card = card.get(1)
        self.assertIsNone(retrieved_card, "Card was not deleted successfully")

if __name__ == "__main__":
    unittest.main()