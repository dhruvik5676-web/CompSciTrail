
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

# Get SQL course
course = Course.objects.get(id=10)

# Create or update quiz
quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="SQL Basic Assessment",
    defaults={
        "description": "Test your knowledge of SQL fundamentals, queries, tables, and database operations.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    ("What does SQL stand for?",
     "Structured Query Language", "Simple Query Language",
     "Standard Question Language", "System Query Language", "A"),

    ("Which SQL command is used to retrieve data?",
     "GET", "SELECT", "OPEN", "FETCH ALL", "B"),

    ("Which SQL command is used to insert new records?",
     "ADD", "CREATE", "INSERT INTO", "UPDATE", "C"),

    ("Which SQL command modifies existing records?",
     "UPDATE", "CHANGE", "MODIFY TABLE", "ALTER", "A"),

    ("Which SQL command deletes records from a table?",
     "REMOVE", "DROP", "CLEAR", "DELETE", "D"),

    ("Which clause is used to filter records?",
     "ORDER BY", "WHERE", "GROUP BY", "SELECT", "B"),

    ("Which SQL keyword removes duplicate results?",
     "UNIQUE", "DISTINCT", "DIFFERENT", "SINGLE", "B"),

    ("Which function counts the number of rows?",
     "SUM()", "TOTAL()", "COUNT()", "NUMBER()", "C"),

    ("Which clause sorts query results?",
     "SORT", "GROUP BY", "ORDER BY", "ARRANGE", "C"),

    ("Which operator checks for a range of values?",
     "IN", "BETWEEN", "LIKE", "RANGE", "B"),

    ("Which command creates a new table?",
     "MAKE TABLE", "NEW TABLE", "INSERT TABLE", "CREATE TABLE", "D"),

    ("Which SQL command removes a table completely?",
     "DELETE", "DROP TABLE", "REMOVE TABLE", "CLEAR TABLE", "B"),

    ("Which constraint uniquely identifies each row?",
     "FOREIGN KEY", "NOT NULL", "PRIMARY KEY", "DEFAULT", "C"),

    ("Which constraint establishes a relationship between tables?",
     "PRIMARY KEY", "FOREIGN KEY", "UNIQUE", "CHECK", "B"),

    ("Which SQL function calculates the average?",
     "AVG()", "MEAN()", "AVERAGE()", "SUM()", "A"),

    ("Which clause groups rows with the same values?",
     "ORDER BY", "WHERE", "GROUP BY", "DISTINCT", "C"),

    ("Which command changes the structure of an existing table?",
     "UPDATE", "ALTER TABLE", "CHANGE DATA", "MODIFY DATABASE", "B"),

    ("Which operator searches for a specified pattern?",
     "BETWEEN", "IN", "LIKE", "MATCHES", "C"),

    ("Which JOIN returns only matching records from both tables?",
     "LEFT JOIN", "RIGHT JOIN", "FULL JOIN", "INNER JOIN", "D"),

    ("Which command is used to save a transaction permanently?",
     "SAVE", "COMMIT", "STORE", "FINISH", "B"),
]

for question_text, a, b, c, d, answer in questions:
    Question.objects.update_or_create(
        quiz=quiz,
        question_text=question_text,
        defaults={
            "option_a": a,
            "option_b": b,
            "option_c": c,
            "option_d": d,
            "correct_answer": answer,
        }
    )

print("\nSQL quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", len(questions))
print("Duration: 30 minutes")
print("Passing mark: 60%")
print("Published:", quiz.is_published)
