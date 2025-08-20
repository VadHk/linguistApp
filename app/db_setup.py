from .models.base import Base, engine
from .library.tools import Tools

def create_tables():
    Tools().print_status("Setting up the database...")
    Base.metadata.create_all(engine)
    Tools().print_status("All tables created successfully.")
