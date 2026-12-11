from config.database import Database

def main():
    db = Database()
    db.init_db()