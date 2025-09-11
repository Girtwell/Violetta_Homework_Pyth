from SubjectTable import Subject

db = Subject("")


def test_insert_subject():
    my_id = 16
    my_title = 'Ethics'
    db.insert_subject(my_id, my_title)
    rows = db.select_subject()
    row1 = rows[-1]
    db.delete_subject(my_id)

    assert row1["subject_id"] == 16
    assert row1["subject_title"] == 'Ethics'


def test_update_subject():
    my_id = 16
    my_title = 'Ethics'
    db.insert_subject(my_id, my_title)
    new_title = 'New subject'
    db.update_subject(new_title, my_id)
    rows = db.select_subject()
    row1 = rows[-1]
    db.delete_subject(my_id)

    assert row1["subject_id"] == 16
    assert row1["subject_title"] == 'New subject'


def test_delete_subject():
    my_id = 16
    my_title = 'Ethics'
    db.insert_subject(my_id, my_title)
    rows = db.select_subject()
    len_before = len(rows)

    db.delete_subject(my_id)
    rows = db.select_subject()
    len_after = len(rows)

    assert len_before - len_after == 1
