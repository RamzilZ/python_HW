import pytest
from sqlalchemy import create_engine, text

db_connection_string = "postgresql://postgres:skyPro26@localhost:5432/QA!"
db = create_engine(db_connection_string)


@pytest.fixture()
def connection():
    with db.connect() as conn:
        yield conn


def test_select(connection):
    result = connection.execute(text("SELECT * FROM student"))
    rows = result.mappings().all()
    print(rows)


def test_insert(connection):
    sql = text("""
        INSERT INTO student ("user_id", "level", "education_form", "subject_id")
        VALUES (:user_id, :level, :education_form, :subject_id)
    """)
    connection.execute(sql, {
        "user_id": 1795,
        "level": "Beginner",
        "education_form": "personal",
        "subject_id": 1
    })


def test_update(connection):
    sql = text("UPDATE student SET level = :level  WHERE user_id = :user_id")
    connection.execute(sql, {
        "level": "Pre-Intermediate",
        "user_id": 1795
    })


def test_delete(connection):
    sql = text("DELETE FROM student WHERE user_id = :user_id")
    connection.execute(sql, {
        "user_id": 1795
    })