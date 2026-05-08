import unittest
import os
import sys

# Add parent directory to path so we can import app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app, db, User
from auth.hashing import hash_password

class LoginTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()
        
        with app.app_context():
            db.create_all()
            user = User(username="testuser", password=hash_password("Test1234"))
            db.session.add(user)
            db.session.commit()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_login_success(self):
        response = self.client.post('/login', data=dict(
            username="testuser",
            password="Test1234"
        ), follow_redirects=True)
        self.assertIn(b'Logged in successfully.', response.data)
        self.assertIn(b'Dashboard', response.data)

    def test_login_failure(self):
        response = self.client.post('/login', data=dict(
            username="testuser",
            password="WrongPassword1"
        ), follow_redirects=True)
        self.assertIn(b'Invalid username or password.', response.data)

if __name__ == '__main__':
    unittest.main()
