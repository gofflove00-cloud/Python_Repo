import pytest

try:
    from lesson_09.subject_table import SubjectTable
except ModuleNotFoundError:
    from subject_table import SubjectTable


@pytest.fixture
def db():
    table = SubjectTable()
    return table


def test_add_subject(db):
    subject_id = 99901
    title = "Автоматизация тестирования"

    db.delete_subject(subject_id)

    try:
        # 1. Добавляем запись в БД
        db.create_subject(subject_id, title)

        # 2. Проверяем, что запись сохранилась с нужными полями
        created = db.get_subject_by_id(subject_id)
        assert created is not None, "Запись не была добавлена в БД"
        assert created["subject_id"] == subject_id
        assert created["subject_title"] == title
    finally:
        # 3. Удаляем созданные данные за собой
        db.delete_subject(subject_id)


def test_update_subject(db):
    subject_id = 99902
    old_title = "Ручное тестирование"
    new_title = "Автоматизация на Python"

    db.delete_subject(subject_id)

    try:
        # Подготовка данных
        db.create_subject(subject_id, old_title)

        # 1. Изменяем запись в БД
        db.update_subject(subject_id, new_title)

        # 2. Проверяем, что данные обновились
        updated = db.get_subject_by_id(subject_id)
        assert updated is not None
        assert updated["subject_title"] == new_title
    finally:
        # 3. Удаляем созданные данные за собой
        db.delete_subject(subject_id)


def test_delete_subject(db):
    subject_id = 99903
    title = "Временный предмет"

    db.delete_subject(subject_id)

    try:
        # Подготовка данных
        db.create_subject(subject_id, title)
        assert db.get_subject_by_id(subject_id) is not None

        # 1. Удаляем запись из БД
        db.delete_subject(subject_id)

        # 2. Проверяем, что запись отсутствует в БД
        deleted = db.get_subject_by_id(subject_id)
        assert deleted is None, "Запись не была удалена из БД"
    finally:
        # Гарантированная очистка при любом исходе теста
        db.delete_subject(subject_id)
