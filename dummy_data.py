from datetime import date

dummy_books = [
    {
        "title": "The Pragmatic Programmer",
        "author": "Andrew Hunt",
        "published_year": 1999,
    },
    {"title": "Clean Code", "author": "Robert C. Martin", "published_year": 2008},
    {"title": "Atomic Habits", "author": "James Clear", "published_year": 2018},
    {"title": "Deep Work", "author": "Cal Newport", "published_year": 2016},
    {"title": "The Lean Startup", "author": "Eric Ries", "published_year": 2011},
    {"title": "Zero to One", "author": "Peter Thiel", "published_year": 2014},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "published_year": 2011},
    {
        "title": "Thinking, Fast and Slow",
        "author": "Daniel Kahneman",
        "published_year": 2011,
    },
    {"title": "Start with Why", "author": "Simon Sinek", "published_year": 2009},
]

dummy_users = [
    {
        "full_name": "Alice Johnson",
        "email": "alice.johnson@example.com",
        "joined_date": date(2023, 1, 15),
    },
    {
        "full_name": "Bob Smith",
        "email": "bob.smith@example.com",
        "joined_date": date(2023, 2, 20),
    },
    {
        "full_name": "Clara O’Neil",
        "email": "clara.oneil@example.com",
        "joined_date": date(2023, 3, 5),
    },
    {
        "full_name": "Daniel Ade",
        "email": "daniel.ade@example.com",
        "joined_date": date(2023, 4, 12),
    },
    {
        "full_name": "Esther Bello",
        "email": "esther.bello@example.com",
        "joined_date": date(2023, 5, 18),
    },
    {
        "full_name": "Frank Udo",
        "email": "frank.udo@example.com",
        "joined_date": date(2023, 6, 1),
    },
    {
        "full_name": "Grace Kim",
        "email": "grace.kim@example.com",
        "joined_date": date(2023, 7, 25),
    },
    {
        "full_name": "Hassan Bakare",
        "email": "hassan.bakare@example.com",
        "joined_date": date(2023, 8, 10),
    },
    {
        "full_name": "Ivy Zhang",
        "email": "ivy.zhang@example.com",
        "joined_date": date(2023, 9, 3),
    },
    {
        "full_name": "James OConnor",
        "email": "james.oconnor@example.com",
        "joined_date": date(2023, 10, 29),
    },
]

dummy_borrow_logs = [
    {"book_id": 1, "member_id": 3, "borrow_date": date(2024, 1, 15)},
    {"book_id": 2, "member_id": 1, "borrow_date": date(2024, 2, 10)},
    {"book_id": 3, "member_id": 5, "borrow_date": date(2024, 3, 5)},
    {"book_id": 4, "member_id": 2, "borrow_date": date(2024, 3, 20)},
    {"book_id": 5, "member_id": 4, "borrow_date": date(2024, 4, 1)},
    {"book_id": 6, "member_id": 7, "borrow_date": date(2024, 4, 12)},
    {"book_id": 7, "member_id": 6, "borrow_date": date(2024, 5, 3)},
    {"book_id": 8, "member_id": 9, "borrow_date": date(2024, 5, 18)},
    {"book_id": 9, "member_id": 10, "borrow_date": date(2024, 6, 7)},
    {"book_id": 10, "member_id": 8, "borrow_date": date(2024, 6, 15)},
]
