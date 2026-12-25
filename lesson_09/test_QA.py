import random

import pytest
from sqlalchemy import create_engine, text

db_connection_string = "postgresql://postgres:skyPro26@localhost:5432/QA!"
db = create_engine(db_connection_string)


@pytest.fixture()
def connection():
    with db.connect() as conn:
        transaction = conn.begin()
        yield conn
        transaction.commit()


def generate_user_id():
    return random.randint(1000, 9999)


def create_student(conn, user_id, level="Beginner",
                   education_form="personal", subject_id=1):
    sql = text(
        'INSERT INTO student ("user_id", "level", "education_form", "subject_id") '
        'VALUES (:user_id, :level, :education_form, :subject_id)'
    )
    result = conn.execute(sql, {
        "user_id": user_id,
        "level": level,
        "education_form": education_form,
        "subject_id": subject_id,
    })
    assert result.rowcount == 1


def delete_student(conn, user_id):
    conn.execute(
        text("DELETE FROM student WHERE user_id = :user_id"),
        {"user_id": user_id},
    )


def test_insert(connection):
    user_id = generate_user_id()
    create_student(connection, user_id)
    try:
        inserted = connection.execute(
            text("SELECT * FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        ).mappings().first()
        assert inserted is not None
        assert inserted["level"] == "Beginner"
        assert inserted["education_form"] == "personal"
        assert inserted["subject_id"] == 1
    finally:
        delete_student(connection, user_id)


def test_select(connection):
    user_id = generate_user_id()
    create_student(connection, user_id, level="Intermediate")
    try:
        rows = connection.execute(
            text("SELECT * FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        ).mappings().all()
        assert len(rows) == 1
        assert rows[0]["level"] == "Intermediate"
        print(rows)
    finally:
        delete_student(connection, user_id)


def test_update(connection):
    user_id = generate_user_id()
    create_student(connection, user_id)
    try:
        result = connection.execute(
            text("UPDATE student SET level = :level WHERE user_id = :user_id"),
            {"level": "Pre-Intermediate", "user_id": user_id},
        )
        assert result.rowcount == 1

        updated = connection.execute(
            text("SELECT level FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        ).mappings().first()
        assert updated is not None
        assert updated["level"] == "Pre-Intermediate"
        print(updated)
    finally:
        delete_student(connection, user_id)


def test_delete(connection):
    user_id = generate_user_id()
    create_student(connection, user_id)
    try:
        result = connection.execute(
            text("DELETE FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        )
        assert result.rowcount == 1

        deleted = connection.execute(
            text("SELECT * FROM student WHERE user_id = :user_id"),
            {"user_id": user_id},
        ).fetchall()
        assert deleted == []
    finally:
        delete_student(connection, user_id)
