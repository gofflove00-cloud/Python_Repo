import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()


class SubjectTable:
    def __init__(self, connection_string=None):
        conn_str = connection_string or os.getenv("DB_CONNECTION_STRING")
        self.db = create_engine(conn_str)

    def get_subject_by_id(self, subject_id):
        sql = text("SELECT * FROM subject WHERE subject_id = :id")
        with self.db.connect() as conn:
            result = conn.execute(sql, {"id": subject_id})
            return result.mappings().first()

    def create_subject(self, subject_id, title):
        sql = text(
            "INSERT INTO subject (subject_id, subject_title) "
            "VALUES (:id, :title)"
        )
        with self.db.begin() as conn:
            conn.execute(sql, {"id": subject_id, "title": title})

    def update_subject(self, subject_id, new_title):
        sql = text(
            "UPDATE subject SET subject_title = :title "
            "WHERE subject_id = :id"
        )
        with self.db.begin() as conn:
            conn.execute(sql, {"id": subject_id, "title": new_title})

    def delete_subject(self, subject_id):
        sql = text("DELETE FROM subject WHERE subject_id = :id")
        with self.db.begin() as conn:
            conn.execute(sql, {"id": subject_id})
