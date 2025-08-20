from sqlalchemy import Column, Integer, String

from .base import Base, SessionLocal

session = SessionLocal()

class Deck(Base):
    __tablename__ = 'decks'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    user_id = Column(Integer)

    # deck_create(name, user_id) -> Deck: Creates a new deck belonging to a user and returns the Deck object.
    def create(self, name, user_id):
        self.name = name
        self.user_id = user_id

        session.add(self)
        session.commit()

        print(f"Deck {self.name} with ID {self.id} created for user {self.user_id}")

        return self
    
    # deck_get_by_id(deck_id) -> Deck: Retrieves a deck by its ID and returns the Deck object.
    def get(self, deck_id):
        return session.query(Deck).filter(Deck.id == deck_id).first()
    
    # deck_update(deck_id, name) -> Deck: Updates the name of a deck and returns the Deck object.
    def update(self, deck_id, name):
        deck = self.get(deck_id)
        if deck:
            deck.name = name
            session.commit()

            print(f"Deck {deck.name} with ID {deck.id} updated for user {deck.user_id}")

            return deck
        return None
    
    # deck_delete_by_id(deck_id) -> bool: Deletes a deck by its ID and returns a Boolean value indicating success or failure.
    def delete(self, deck_id):
        deck = self.get(deck_id)
        if deck:
            session.delete(deck)
            session.commit()
            return True
        return False