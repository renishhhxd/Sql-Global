PER_TOPIC = 15

TOPIC_GROUPS = [
    {"name": "Basics", "topics": [
        ("data-types", "Data Types"),
        ("commands", "Commands (DDL, DQL, DML, DCL, TCL)"),
    ]},
    {"name": "Operators", "topics": [
        ("logical", "Logical"), ("like", "LIKE"), ("in", "IN"), ("not", "NOT"),
        ("not-equal", "NOT EQUAL"), ("is-null", "IS NULL"), ("union", "UNION"),
        ("union-all", "UNION ALL"), ("except", "EXCEPT"), ("between", "BETWEEN"),
        ("all-any", "ALL & ANY"), ("intersect", "INTERSECT"), ("exists", "EXISTS"),
        ("case", "CASE"),
    ]},
    {"name": "Constraints", "topics": [
        ("not-null", "NOT NULL"), ("primary-key", "Primary Key"), ("foreign-key", "Foreign Key"),
        ("composite-key", "Composite Key"), ("unique", "Unique"), ("alternate-key", "Alternate Key"),
        ("check", "CHECK"), ("default", "DEFAULT"),
    ]},
    {"name": "Functions", "topics": [
        ("date", "Date"), ("string", "String"), ("numeric", "Numeric"),
        ("aggregate", "Statistical (Aggregate)"), ("json", "JSON"), ("conversion", "Conversion"),
        ("ltrim", "LTRIM"), ("upper", "UPPER"), ("rtrim", "RTRIM"),
        ("regex", "Regular Expressions"),
    ]},
    {"name": "Advanced", "topics": [
        ("views", "SQL Views"), ("subquery", "SQL Subquery"),
    ]},
]

TOPIC_NAMES = {slug: name for g in TOPIC_GROUPS for slug, name in g["topics"]}