
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

# Get Java course
course = Course.objects.get(id=2)

# Create or update Java quiz
quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Java Programming – Basic Assessment",
    defaults={
        "description": "Test your knowledge of Java fundamentals, syntax, variables, data types, operators, conditions, loops, arrays, OOP and exception handling.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "Who developed Java?",
        "James Gosling",
        "Dennis Ritchie",
        "Guido van Rossum",
        "Bjarne Stroustrup",
        "A"
    ),
    (
        "Which company originally developed Java?",
        "Microsoft",
        "Sun Microsystems",
        "Google",
        "Apple",
        "B"
    ),
    (
        "Which extension is used for Java source files?",
        ".class",
        ".js",
        ".java",
        ".py",
        "C"
    ),
    (
        "Which method is the entry point of a Java application?",
        "start()",
        "main()",
        "run()",
        "execute()",
        "B"
    ),
    (
        "Which keyword is used to create a class in Java?",
        "class",
        "struct",
        "define",
        "object",
        "A"
    ),
    (
        "Which data type stores whole numbers?",
        "float",
        "boolean",
        "int",
        "char",
        "C"
    ),
    (
        "Which keyword is used to create an object?",
        "object",
        "new",
        "create",
        "class",
        "B"
    ),
    (
        "Which operator is used for equality comparison?",
        "=",
        "!=",
        "==",
        "===",
        "C"
    ),
    (
        "Which keyword is used for inheritance in Java classes?",
        "implements",
        "extends",
        "inherits",
        "super",
        "B"
    ),
    (
        "Which keyword is used to implement an interface?",
        "extends",
        "interface",
        "implements",
        "import",
        "C"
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
        "Which keyword is used to stop a loop?",
        "stop",
        "exit",
        "break",
        "return",
        "C"
    ),
    (
        "Which symbol is used to end a Java statement?",
        ":",
        ".",
        ";",
        ",",
        "C"
    ),
    (
        "Which package contains the Scanner class?",
        "java.io",
        "java.util",
        "java.lang",
        "java.net",
        "B"
    ),
    (
        "Which method is used to find the length of a String?",
        "size()",
        "count()",
        "length()",
        "getLength()",
        "C"
    ),
    (
        "Which concept allows the same method name with different parameters?",
        "Inheritance",
        "Encapsulation",
        "Method overloading",
        "Abstraction",
        "C"
    ),
    (
        "Which keyword prevents a class from being inherited?",
        "static",
        "final",
        "private",
        "const",
        "B"
    ),
    (
        "Which access modifier allows access from anywhere?",
        "private",
        "protected",
        "default",
        "public",
        "D"
    ),
    (
        "Which block is used to handle exceptions?",
        "try-catch",
        "if-else",
        "switch-case",
        "for-while",
        "A"
    ),
    (
        "Which keyword is used to inherit a parent class constructor or members?",
        "this",
        "super",
        "static",
        "final",
        "B"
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

print("Java quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
