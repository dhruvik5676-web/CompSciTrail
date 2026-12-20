
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

# Get C++ course (ID 3)
course = Course.objects.get(id=3)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="C++ Programming – Basic Assessment",
    defaults={
        "description": "Test your knowledge of C++ fundamentals, syntax, variables, data types, operators, conditions, loops, arrays, functions, pointers and OOP.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "Who developed C++?",
        "James Gosling",
        "Bjarne Stroustrup",
        "Dennis Ritchie",
        "Guido van Rossum",
        "B"
    ),
    (
        "Which extension is commonly used for C++ source files?",
        ".java",
        ".py",
        ".cpp",
        ".html",
        "C"
    ),
    (
        "Which header file is commonly used for input and output?",
        "stdio.h",
        "iostream",
        "string.h",
        "math.h",
        "B"
    ),
    (
        "Which object is used to display output in C++?",
        "cin",
        "cout",
        "print",
        "scanf",
        "B"
    ),
    (
        "Which operator is used for input with cin?",
        "<<",
        ">>",
        "==",
        "&&",
        "B"
    ),
    (
        "Which function is the starting point of a C++ program?",
        "start()",
        "main()",
        "run()",
        "begin()",
        "B"
    ),
    (
        "Which data type stores whole numbers?",
        "float",
        "char",
        "int",
        "bool",
        "C"
    ),
    (
        "Which symbol is used to end a C++ statement?",
        ":",
        ".",
        ";",
        ",",
        "C"
    ),
    (
        "Which operator is used to find the remainder?",
        "/",
        "%",
        "*",
        "+",
        "B"
    ),
    (
        "Which keyword is used for a conditional statement?",
        "loop",
        "if",
        "repeat",
        "check",
        "B"
    ),
    (
        "Which loop executes at least once?",
        "for",
        "while",
        "do-while",
        "foreach",
        "C"
    ),
    (
        "Which keyword is used to define a class?",
        "object",
        "struct",
        "class",
        "define",
        "C"
    ),
    (
        "Which concept allows a class to acquire properties of another class?",
        "Encapsulation",
        "Inheritance",
        "Abstraction",
        "Compilation",
        "B"
    ),
    (
        "Which operator is used to access members through an object?",
        "->",
        ".",
        "::",
        "&",
        "B"
    ),
    (
        "Which operator is used to access members through a pointer?",
        ".",
        "::",
        "->",
        "%",
        "C"
    ),
    (
        "Which keyword is used to declare a constant variable?",
        "constant",
        "fixed",
        "const",
        "final",
        "C"
    ),
    (
        "Which keyword is used to allocate memory dynamically in C++?",
        "malloc",
        "new",
        "create",
        "alloc",
        "B"
    ),
    (
        "Which keyword is used to release memory allocated using new?",
        "remove",
        "free",
        "delete",
        "clear",
        "C"
    ),
    (
        "Which feature allows multiple functions with the same name but different parameters?",
        "Inheritance",
        "Function overloading",
        "Encapsulation",
        "Abstraction",
        "B"
    ),
    (
        "Which access specifier makes class members accessible only inside the class?",
        "public",
        "protected",
        "private",
        "global",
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

print("C++ quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
