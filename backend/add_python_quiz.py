
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

# Get Python course using its ID
course = Course.objects.get(id=1)

# Create or update the quiz
quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Python Programming – Basic Assessment",
    defaults={
        "description": "Test your knowledge of Python fundamentals, variables, data types, operators, conditions, loops, functions and collections.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "Who developed Python?",
        "James Gosling",
        "Guido van Rossum",
        "Dennis Ritchie",
        "Bjarne Stroustrup",
        "B"
    ),
    (
        "Which extension is used for Python files?",
        ".java",
        ".html",
        ".py",
        ".cpp",
        "C"
    ),
    (
        "Which function is used to display output in Python?",
        "print()",
        "display()",
        "show()",
        "output()",
        "A"
    ),
    (
        "Which symbol is used for a single-line comment in Python?",
        "//",
        "/*",
        "#",
        "--",
        "C"
    ),
    (
        "Which of the following is a valid variable name?",
        "2name",
        "student_name",
        "student-name",
        "class",
        "B"
    ),
    (
        "Which data type stores whole numbers?",
        "float",
        "str",
        "int",
        "list",
        "C"
    ),
    (
        "What is the output of 10 // 3?",
        "3.33",
        "3",
        "1",
        "4",
        "B"
    ),
    (
        "Which operator is used for exponentiation?",
        "^",
        "**",
        "//",
        "%",
        "B"
    ),
    (
        "Which function is used to get user input?",
        "scan()",
        "input()",
        "get()",
        "read()",
        "B"
    ),
    (
        "Which keyword is used for a conditional statement?",
        "for",
        "while",
        "if",
        "def",
        "C"
    ),
    (
        "Which keyword is used to define a function?",
        "function",
        "define",
        "def",
        "fun",
        "C"
    ),
    (
        "Which loop is commonly used to iterate over a sequence?",
        "for",
        "switch",
        "do",
        "repeat",
        "A"
    ),
    (
        "Which data type stores multiple values in an ordered, changeable collection?",
        "tuple",
        "list",
        "int",
        "bool",
        "B"
    ),
    (
        "Which brackets are used to create a list?",
        "()",
        "{}",
        "[]",
        "<>",
        "C"
    ),
    (
        "Which data type is immutable?",
        "list",
        "dictionary",
        "set",
        "tuple",
        "D"
    ),
    (
        "Which method adds an item to the end of a list?",
        "add()",
        "append()",
        "insert_end()",
        "push()",
        "B"
    ),
    (
        "What does len() return?",
        "The data type",
        "The length of an object",
        "The memory address",
        "The last item",
        "B"
    ),
    (
        "Which keyword is used to handle exceptions?",
        "catch",
        "error",
        "try",
        "check",
        "C"
    ),
    (
        "What is the output of bool(0)?",
        "True",
        "False",
        "0",
        "None",
        "B"
    ),
    (
        "Which keyword is used to import a module?",
        "include",
        "using",
        "import",
        "module",
        "C"
    ),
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

print("Python quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
