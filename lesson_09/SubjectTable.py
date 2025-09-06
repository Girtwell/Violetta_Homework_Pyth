from sqlalchemy import create_engine
from sqlalchemy.sql import text


class Subject:
    scripts = {
        "select_subject": text("SELECT * from subject"),
        "insert_subject": text(
            "INSERT INTO subject (\"subject_id\", \"subject_title\") VALUES(:id, :title)"),
        "update subject": text(
            "UPDATE subject SET subject_title = :new_tit WHERE subject_id =:id"
            ),
        "delete subject": text(
            "DELETE FROM subject WHERE subject_id = :id")
      }

    def __init__(self, connection_string):
        self.db = create_engine(connection_string)

    def select_subject(self):
        return self.db.execute(self.scripts["select_subject"]).fetchall()

    def insert_subject(self, my_id, my_title):
        return self.db.execute(
            self.scripts["insert_subject"], id=my_id, title=my_title)

    def update_subject(self, new_title, my_id):
        return self.db.execute(self.scripts["update subject"],
                               new_tit=new_title, id=my_id)

    def delete_subject(self, my_id):
        return self.db.execute(self.scripts["delete subject"], id=my_id)
