from sqlalchemy import create_engine
from sqlalchemy.sql import text

db_connection_string = ""
db = create_engine(db_connection_string)


def test_insert_subject():
    db = create_engine(db_connection_string)
    sql_insert = text(
        "INSERT INTO subject (\"subject_id\", \"subject_title\") VALUES(:id, :title)")
    my_params = {
        'id': 16,
        'title': 'Ethics'
    }
    db.execute(sql_insert, my_params)
    rows = db.execute("select * from subject").fetchall()
    row1 = rows[-1]

    sql_delete = text("delete FROM subject WHERE subject_title = :title")
    db.execute(sql_delete, my_params)

    assert row1["subject_id"] == 16
    assert row1["subject_title"] == 'Ethics'


def test_update_subject():
    db = create_engine(db_connection_string)
    sql_insert = text(
        "INSERT INTO subject (\"subject_id\", \"subject_title\") VALUES(:id, :title)")
    my_params = {
        'id': 16,
        'title': 'Ethics'
    }
    db.execute(sql_insert, my_params)

    sql_update = text(
        "UPDATE subject SET subject_title = :new_tit WHERE subject_id = 16")
    new_params = {
        'new_tit': 'New subject'
    }
    db.execute(sql_update, new_params)

    rows = db.execute("select * from subject").fetchall()
    row1 = rows[-1]

    sql_delete = text("delete FROM subject WHERE subject_title = :new_tit")
    db.execute(sql_delete, new_params)

    assert row1["subject_id"] == 16
    assert row1["subject_title"] == 'New subject'


def test_delete_subject():
    sql_insert = text(
        "INSERT INTO subject (\"subject_id\", \"subject_title\") VALUES(:id, :title)")
    my_params = {
        'id': 16,
        'title': 'Ethics'
    }

    db.execute(sql_insert, my_params)
    rows = db.execute("select * from subject").fetchall()
    len_before = len(rows)

    sql_delete = text("DELETE FROM subject WHERE subject_id = :id")
    db.execute(sql_delete, my_params)

    rows = db.execute("select * from subject").fetchall()
    len_after = len(rows)

    assert len_before - len_after == 1
