NORMAL = [
    # ---------- EASY ----------
    {"id": "E1", "level": "easy", "title": "All members",
     "text": "Show all columns for every member.",
     "solution": "SELECT * FROM members;", "ordered": False},
    {"id": "E2", "level": "easy", "title": "Expensive books",
     "text": "Show the title and price of books that cost more than 500.",
     "solution": "SELECT title, price FROM books WHERE price > 500;", "ordered": False},
    {"id": "E3", "level": "easy", "title": "Fiction by price",
     "text": "Show the titles of Fiction books, cheapest first.",
     "solution": "SELECT title FROM books WHERE genre = 'Fiction' ORDER BY price ASC;", "ordered": True},
    {"id": "E4", "level": "easy", "title": "Two cities",
     "text": "Show the names of members who live in Junagadh or Surat.",
     "solution": "SELECT name FROM members WHERE city IN ('Junagadh', 'Surat');", "ordered": False},
    {"id": "E5", "level": "easy", "title": "Top 3 prices",
     "text": "Show the title and price of the 3 most expensive books, most expensive first.",
     "solution": "SELECT title, price FROM books ORDER BY price DESC LIMIT 3;", "ordered": True},
    {"id": "E6", "level": "easy", "title": "Missing city",
     "text": "Show the names of members whose city is not recorded.",
     "solution": "SELECT name FROM members WHERE city IS NULL;", "ordered": False},

    # ---------- MEDIUM ----------
    {"id": "M1", "level": "medium", "title": "Books per genre",
     "text": "Show each genre and how many books it has.",
     "solution": "SELECT genre, COUNT(*) FROM books GROUP BY genre;", "ordered": False},
    {"id": "M2", "level": "medium", "title": "Book and author",
     "text": "Show each book title with the name of its author.",
     "solution": "SELECT b.title, a.name FROM books b JOIN authors a ON b.author_id = a.author_id;", "ordered": False},
    {"id": "M3", "level": "medium", "title": "Popular genres",
     "text": "Show the genres that have at least 3 books, with the number of books.",
     "solution": "SELECT genre, COUNT(*) FROM books GROUP BY genre HAVING COUNT(*) >= 3;", "ordered": False},
    {"id": "M4", "level": "medium", "title": "Active borrowers",
     "text": "Show the names of members who have borrowed at least one book. Each name once.",
     "solution": "SELECT DISTINCT m.name FROM members m JOIN loans l ON m.member_id = l.member_id;", "ordered": False},
    {"id": "M5", "level": "medium", "title": "Average price",
     "text": "Show each genre and its average price rounded to 2 decimals, highest average first.",
     "solution": "SELECT genre, ROUND(AVG(price), 2) FROM books GROUP BY genre ORDER BY AVG(price) DESC;", "ordered": True},
    {"id": "M6", "level": "medium", "title": "Loans per member",
     "text": "Show every member's name and how many loans they have, including members with none.",
     "solution": "SELECT m.name, COUNT(l.loan_id) FROM members m LEFT JOIN loans l ON m.member_id = l.member_id GROUP BY m.member_id, m.name;", "ordered": False},

    # ---------- HARD ----------
    {"id": "H1", "level": "hard", "title": "Above average",
     "text": "Show the titles of books that cost more than the average price of all books.",
     "solution": "SELECT title FROM books WHERE price > (SELECT AVG(price) FROM books);", "ordered": False},
    {"id": "H2", "level": "hard", "title": "Never borrowed",
     "text": "Show the titles of books that were never loaned.",
     "solution": "SELECT title FROM books WHERE book_id NOT IN (SELECT book_id FROM loans);", "ordered": False},
    {"id": "H3", "level": "hard", "title": "Rank in genre",
     "text": "For each book show genre, title, price and its price rank within its genre (1 = most expensive).",
     "solution": "SELECT genre, title, price, RANK() OVER (PARTITION BY genre ORDER BY price DESC) FROM books;", "ordered": False},
    {"id": "H4", "level": "hard", "title": "Frequent borrowers",
     "text": "Show the name and loan count of members who have more than 2 loans.",
     "solution": "WITH c AS (SELECT member_id, COUNT(*) AS n FROM loans GROUP BY member_id) SELECT m.name, c.n FROM members m JOIN c ON m.member_id = c.member_id WHERE c.n > 2;", "ordered": False},
]

# Topic questions go here in Part C. Format of one question:
# {"id": "LIKE-1", "topic": "like", "level": "easy", "db": "topic_like",
#  "title": "...", "text": "...", "solution": "SELECT ...;", "ordered": False}
#  TOPIC = []

from topic_questions import TOPIC_QUESTIONS
TOPIC = TOPIC_QUESTIONS

# The 80 mastery questions go here in Part D.
MASTERY = []

for q in NORMAL:
    q["db"] = "library"
for q in MASTERY:
    q["db"] = "mastery"

BY_ID = {q["id"]: q for q in NORMAL + TOPIC + MASTERY}