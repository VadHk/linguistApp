from app.db_setup import create_tables
from app.models import *

def linguist_app():
    try:
        # Create tables if they do not exist
        create_tables()

        # Usage of Card model
        card = Card()
        card = card.create(user_id=1, word='Hello', translation='Привіт', tip='Greeting in English')
        print(f"Card created: {card.word} - {card.translation}")

        # Usage of Deck model
        deck = Deck()
        deck = deck.create(name='My First Deck', user_id=1)
        print(f"Deck created: {deck.name}")

        # Usage of User model
        user = User()
        user = user.create(name='James', email='james@ex.ua', password='password123')
        print(f"User created: {user.name} - {user.email}")
    except Exception as e:
        print(f"Error during operations: {e}")


if __name__ == "__main__":
    linguist_app()

