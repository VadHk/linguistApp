from sqlalchemy import Column, Integer, String

from .base import Base, SessionLocal

session = SessionLocal()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

    # user_create(name, email, password) -> User: Creates a new user and returns the User object.
    def create(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password

        session.add(self)
        session.commit()

        print(f"User {self.name} with {self.id} created with email {self.email}")

        return self

    # user_get_by_id(user_id) -> User: Retrieves a user by their ID and returns the User object.
    def get(self, user_id):
        return session.query(User).filter(User.id == user_id).first()
    
    #user_update_name(user_id, name) -> User: Updates the name of a user and returns the User object.
    def update_name(self, user_id, name):
        user = self.get(user_id)
        if user:
            user.name = name
            session.commit()

            print(f"User {user.name} with {user.id} created with email {user.email}")

            return user
        return None
    
    # user_change_password(user_id, old_password, new_password) -> bool: Changes the password of a user and returns a Boolean value indicating success or failure.
    def change_password(self, user_id, old_password, new_password):
        user = self.get(user_id)
        if user and user.password == old_password:
            user.password = new_password
            session.commit()
            return True
        return False
    
    # user_delete_by_id(user_id) -> bool: Deletes a user by their ID and returns a Boolean value indicating success or failure.
    def delete(self, user_id):
        user = self.get(user_id)
        if user:
            session.delete(user)
            session.commit()
            return True
        return False
    
