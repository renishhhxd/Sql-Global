import sqlite3
import time

LIBRARY_SCHEMA = """
CREATE TABLE authors (author_id INTEGER PRIMARY KEY, name TEXT, country TEXT);
CREATE TABLE books (book_id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER, genre TEXT, year INTEGER, price INTEGER);
CREATE TABLE members (member_id INTEGER PRIMARY KEY, name TEXT, city TEXT, joined TEXT);
CREATE TABLE loans (loan_id INTEGER PRIMARY KEY, book_id INTEGER, member_id INTEGER, loan_date TEXT, return_date TEXT);

INSERT INTO authors VALUES
(1,'Aarav Mehta','India'),(2,'Lena Fischer','Germany'),(3,'Sofia Rossi','Italy'),
(4,'Daniel Brooks','USA'),(5,'Priya Nair','India'),(6,'Kenji Sato','Japan');

INSERT INTO books VALUES
(1,'Silent Rivers',1,'Fiction',2018,350),(2,'Data Dreams',4,'Science',2020,620),
(3,'Old Maps',2,'History',2009,410),(4,'The Last Harbor',3,'Fiction',2015,299),
(5,'Quantum Garden',4,'Science',2022,750),(6,'Spice Routes',5,'History',2012,380),
(7,'Paper Moons',6,'Fiction',2021,330),(8,'Code Atlas',1,'Technology',2019,890),
(9,'Iron Kingdoms',2,'History',2016,520),(10,'Night Index',5,'Fiction',2023,310),
(11,'Cloud Notes',4,'Technology',2021,780),(12,'Tiny Habits of Stars',6,'Science',2017,450);

INSERT INTO members VALUES
(1,'Riya Shah','Junagadh','2022-03-14'),(2,'Jay Patel','Rajkot','2021-07-01'),
(3,'Meera Joshi','Junagadh','2023-01-20'),(4,'Kabir Singh','Ahmedabad','2020-11-05'),
(5,'Anaya Rao','Surat','2022-09-09'),(6,'Dev Trivedi','Rajkot','2023-06-18'),
(7,'Isha Desai',NULL,'2024-02-11'),(8,'Omar Khan','Surat','2021-02-25');

INSERT INTO loans VALUES
(1,1,1,'2024-01-05','2024-01-19'),(2,2,1,'2024-02-10',NULL),
(3,3,2,'2024-01-12','2024-01-30'),(4,1,3,'2024-03-01','2024-03-15'),
(5,5,4,'2024-03-05',NULL),(6,8,2,'2024-03-10','2024-03-25'),
(7,2,5,'2024-04-02','2024-04-16'),(8,4,1,'2024-04-08',NULL),
(9,8,6,'2024-04-15','2024-04-29'),(10,10,3,'2024-05-01',NULL),
(11,7,8,'2024-05-06','2024-05-20'),(12,2,4,'2024-05-12','2024-05-26'),
(13,11,5,'2024-06-03',NULL),(14,8,1,'2024-06-10','2024-06-24');
"""

# Every database used by the practice modes lives here.
# Topic databases and the mastery database are added in later parts.
DATABASES = {
    "library": {
        "schema": LIBRARY_SCHEMA,
        "tables": ["authors", "books", "members", "loans"],
    },
}

from topic_databases import TOPIC_DATABASES
DATABASES.update(TOPIC_DATABASES)

# Only read operations are allowed, so users cannot change or delete data.
ALLOWED = {
    sqlite3.SQLITE_SELECT,
    sqlite3.SQLITE_READ,
    sqlite3.SQLITE_FUNCTION,
    sqlite3.SQLITE_RECURSIVE,
}


def make_db(name):
    conn = sqlite3.connect(":memory:")
    conn.executescript(DATABASES[name]["schema"])
    return conn


def _authorizer(action, *args):
    return sqlite3.SQLITE_OK if action in ALLOWED else sqlite3.SQLITE_DENY


def get_tables(name):
    conn = make_db(name)
    tables = []
    for t in DATABASES[name]["tables"]:
        cur = conn.execute("SELECT * FROM " + t)
        columns = [d[0] for d in cur.description]
        tables.append({"name": t, "columns": columns, "rows": [list(r) for r in cur.fetchall()]})
    conn.close()
    return tables


def run_query(name, sql, limit=200):
    """Run one read-only query. Returns (columns, rows, truncated)."""
    conn = make_db(name)
    conn.set_authorizer(_authorizer)
    start = time.time()
    conn.set_progress_handler(lambda: 1 if time.time() - start > 2 else 0, 10000)
    try:
        cur = conn.execute(sql)
        columns = [d[0] for d in cur.description] if cur.description else []
        rows = [list(r) for r in cur.fetchmany(limit + 1)]
    finally:
        conn.close()
    return columns, rows[:limit], len(rows) > limit