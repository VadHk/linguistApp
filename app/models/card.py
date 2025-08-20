from sqlalchemy import Column, Integer, String

from .base import Base, SessionLocal

session = SessionLocal()

class Card(Base):
    __tablename__ = 'cards'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    word = Column(String)
    translation = Column(String)
    tip = Column(String)

    # card_create(user_id, word, translation, tip) -> Card: Creates a new flashcard and returns the Card object.
    def create(self, user_id, word, translation, tip):
        self.user_id=user_id
        self.word=word
        self.translation=translation
        self.tip=tip
        session.add(self)
        session.commit()

        return self
    
    # card_get_by_id(card_id) -> Card: Retrieves a flashcard by its ID and returns the Card object.
    def get(self, card_id):
        return session.query(Card).filter(Card.id == card_id).first()
    
    # card_filter(sub_word) -> tuple[Card]: Retrieves all flashcards containing a substring in either the word, translation, or tip fields and returns a tuple of Card objects.
    def filter(self, sub_word):
        return session.query(Card).filter(
            (Card.word.ilike(f'%{sub_word}%')) |
            (Card.translation.ilike(f'%{sub_word}%')) |
            (Card.tip.ilike(f'%{sub_word}%'))
        ).all()
    
    # card_update(card_id, word=None, translation=None, tip=None) -> Card: Updates the fields of a flashcard and returns the Card object.
    def update(self, card_id, word=None, translation=None, tip=None):
        card = self.get(card_id)
        if card:
            if word:
                card.word = word
            if translation:
                card.translation = translation
            if tip:
                card.tip = tip
            session.commit()

            return card
        return None
    
    # card_delete_by_id(card_id) -> bool: Deletes a flashcard by its ID and returns a Boolean value indicating success or failure.
    def delete(self, card_id):
        card = self.get(card_id)
        if card:
            session.delete(card)
            session.commit()
            return True
        return False