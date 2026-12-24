import pytest
from sqlalchemy import create_engine, text

db_connection_string = "postgresql://postgres:skyPro26@localhost:5432/QA!"
db = create_engine(db_connection_string)

TEST_USER_ID = 1795


@pytest.fixture()
def connection():
    with db.connect() as conn:
        transaction = conn.begin()
        yield conn
        transaction.commit()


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


def test_select(connection):
    result = connection.execute(
        text("SELECT * FROM student WHERE user_id = :user_id"),
        {"user_id": TEST_USER_ID},
    )
    rows = result.mappings().all()
    print(rows)
    assert rows is not None


def test_insert(connection):
    create_student(connection, TEST_USER_ID)
    try:
        inserted = connection.execute(
            text("SELECT * FROM student WHERE user_id = :user_id"),
            {"user_id": TEST_USER_ID},
        ).mappings().first()
        assert inserted is not None
        assert inserted["level"] == "Beginner"
        assert inserted["education_form"] == "personal"
        assert inserted["subject_id"] == 1
    finally:
        delete_student(connection, TEST_USER_ID)


def test_update(connection):
    create_student(connection, TEST_USER_ID)
    try:
        result = connection.execute(
            text("UPDATE student SET level = :level WHERE user_id = :user_id"),
            {"level": "Pre-Intermediate", "user_id": TEST_USER_ID},
        )
        assert result.rowcount == 1

        updated = connection.execute(
            text("SELECT level FROM student WHERE user_id = :user_id"),
            {"user_id": TEST_USER_ID},
        ).mappings().first()
        assert updated is not None
        assert updated["level"] == "Pre-Intermediate"
    finally:
        delete_student(connection, TEST_USER_ID)


def test_delete(connection):
    create_student(connection, TEST_USER_ID)
    try:
        result = connection.execute(
            text("DELETE FROM student WHERE user_id = :user_id"),
            {"user_id": TEST_USER_ID},
        )
        assert result.rowcount == 1

        deleted = connection.execute(
            text("SELECT * FROM student WHERE user_id = :user_id"),
            {"user_id": TEST_USER_ID},
        ).fetchall()
        assert deleted == []
    finally:
        delete_student(connection, TEST_USER_ID)