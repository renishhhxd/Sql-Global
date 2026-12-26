import sqlite3
from flask import Flask, render_template, request, jsonify, abort, url_for

from database import get_tables, run_query
from questions import NORMAL, TOPIC, MASTERY, BY_ID
from topics import TOPIC_GROUPS, TOPIC_NAMES, PER_TOPIC

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


# ---------- practice pages ----------

def public(qs):
    return [{"id": q["id"], "level": q["level"], "title": q["title"],
             "text": q["text"], "db": q["db"]} for q in qs]


def session_page(qs, **cfg):
    dbs = sorted({q["db"] for q in qs})
    return render_template("session.html", cfg=cfg, questions=public(qs),
                           tables_by_db={d: get_tables(d) for d in dbs})


@app.route("/practice")
def practice():
    return render_template(
        "practice.html",
        normal_ids=[q["id"] for q in NORMAL],
        topic_ids=[q["id"] for q in TOPIC],
        mastery_ids=[q["id"] for q in MASTERY],
        topic_total=len(TOPIC_NAMES),
        topic_questions=len(TOPIC_NAMES) * PER_TOPIC,
    )


@app.route("/practice/normal")
def practice_normal():
    return session_page(NORMAL, title="Normal practice",
                        subtitle="Easy, Medium and Hard questions on mixed SQL concepts.",
                        tabs=True, back_label="All practice modes", back_url=url_for("practice"))


@app.route("/practice/topics")
def practice_topics():
    ready = {}
    for q in TOPIC:
        ready.setdefault(q["topic"], []).append(q["id"])
    return render_template("topics.html", groups=TOPIC_GROUPS, ready=ready, per=PER_TOPIC)


@app.route("/practice/topics/<slug>")
def practice_topic(slug):
    if slug not in TOPIC_NAMES:
        abort(404)
    qs = [q for q in TOPIC if q["topic"] == slug]
    return session_page(qs, title=TOPIC_NAMES[slug],
                        subtitle="%d questions on this topic." % PER_TOPIC,
                        tabs=False, back_label="All topics", back_url=url_for("practice_topics"))


@app.route("/practice/mastery")
def practice_mastery():
    return session_page(MASTERY, title="Mastery: 80 questions",
                        subtitle="Every core concept in one set, on its own database.",
                        tabs=False, back_label="All practice modes", back_url=url_for("practice"))


@app.route("/discussion")
def discussion():
    return render_template("discussion.html")


@app.route("/learn")
def learn():
    return render_template("learn.html")


# ---------- practice API ----------

def safe_run(db, sql, limit=200):
    if not sql.strip():
        return None, "Write a query first."
    try:
        return run_query(db, sql, limit), None
    except sqlite3.Error as e:
        msg = str(e)
        if "authorized" in msg:
            msg = "Only SELECT queries are allowed here."
        elif "interrupted" in msg:
            msg = "The query took too long."
        return None, msg


def normalize(rows):
    return [tuple(round(float(v), 6) if isinstance(v, (int, float)) else v for v in r) for r in rows]


def same_result(user_rows, expected_rows, ordered):
    a, b = normalize(user_rows), normalize(expected_rows)
    if not ordered:
        key = lambda r: tuple(str(x) for x in r)
        a, b = sorted(a, key=key), sorted(b, key=key)
    return a == b


@app.route("/api/run", methods=["POST"])
def api_run():
    data = request.get_json(silent=True) or {}
    q = BY_ID.get(data.get("id"))
    if q is None:
        return jsonify(ok=False, error="Unknown question."), 404
    result, error = safe_run(q["db"], str(data.get("sql", ""))[:2000])
    if error:
        return jsonify(ok=False, error=error)
    columns, rows, truncated = result
    return jsonify(ok=True, columns=columns, rows=rows, truncated=truncated)


@app.route("/api/check", methods=["POST"])
def api_check():
    data = request.get_json(silent=True) or {}
    q = BY_ID.get(data.get("id"))
    if q is None:
        return jsonify(ok=False, error="Unknown question."), 404
    result, error = safe_run(q["db"], str(data.get("sql", ""))[:2000], limit=1000)
    if error:
        return jsonify(ok=False, error=error)
    columns, rows, truncated = result
    _, exp_rows, _ = run_query(q["db"], q["solution"], 1000)
    correct = same_result(rows, exp_rows, q["ordered"])
    return jsonify(ok=True, correct=correct, columns=columns, rows=rows[:200], truncated=len(rows) > 200)


@app.route("/api/solution/<qid>")
def api_solution(qid):
    q = BY_ID.get(qid)
    if q is None:
        return jsonify(error="Unknown question."), 404
    return jsonify(solution=q["solution"])


if __name__ == "__main__":
    app.run(debug=True)