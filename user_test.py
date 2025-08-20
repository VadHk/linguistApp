import unittest
from app.models import User

class UserTest(unittest.TestCase):
    def test_user_create(self):
        user = User()
        user = user.create(name='Test User', email='em@ex.ua', password='test123')
        self.assertIsNotNone(user, "User should be created")
        self.assertEqual(user.name, 'Test User', "Name should match")
        self.assertEqual(user.email, 'em@ex.ua', "Email should match")
        self.assertTrue(user.check_password('test123'), "Password should match")

    def test_user_get(self):
        user = User()
        user = user.get(user_id=1)
        self.assertIsNotNone(user, "User should be found")

    def test_user_update(self):
        user = User()
        updated_name = 'Updated User'
        user = user.update_name(user_id=1, name=updated_name)
        self.assertIsNotNone(user, "User should be updated")
        if user is None:
            self.fail("User should not be None after update")
        self.assertEqual(user.name, updated_name, "Name should be updated")

    def test_user_change_password(self):
        user = User()
        success = user.change_password(user_id=1, old_password='test123', new_password='newpass123')
        self.assertTrue(success, "Password should be changed successfully")
        user = user.get(user_id=1)
        if user is None:
            self.fail("User should be found after password change")
        self.assertTrue(user.check_password('newpass123'), "New password should match")

    def test_user_delete(self):
        user = User()
        success = user.delete(user_id=1)
        self.assertTrue(success, "User should be deleted successfully")
        user = user.get(user_id=1)
        self.assertIsNone(user, "User should not be found after deletion")

if __name__ == "__main__":
    unittest.main()