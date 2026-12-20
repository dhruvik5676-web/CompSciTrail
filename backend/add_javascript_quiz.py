
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

# Get JavaScript course (ID 4)
course = Course.objects.get(id=4)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="JavaScript Programming – Basic Assessment",
    defaults={
        "description": "Test your knowledge of JavaScript fundamentals, variables, data types, operators, conditions, loops, functions, arrays, objects and DOM.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "Who created JavaScript?",
        "James Gosling",
        "Brendan Eich",
        "Guido van Rossum",
        "Dennis Ritchie",
        "B"
    ),
    (
        "Which company originally developed JavaScript?",
        "Microsoft",
        "Netscape",
        "Google",
        "Apple",
        "B"
    ),
    (
        "Which extension is commonly used for JavaScript files?",
        ".java",
        ".py",
        ".js",
        ".cpp",
        "C"
    ),
    (
        "Which keyword can declare a block-scoped variable that can be reassigned?",
        "const",
        "let",
        "static",
        "define",
        "B"
    ),
    (
        "Which keyword declares a variable that cannot be reassigned?",
        "var",
        "let",
        "const",
        "value",
        "C"
    ),
    (
        "Which function displays a message in the browser console?",
        "print()",
        "echo()",
        "console.log()",
        "display()",
        "C"
    ),
    (
        "Which operator checks strict equality?",
        "=",
        "==",
        "===",
        "!=",
        "C"
    ),
    (
        "Which data type represents true or false?",
        "String",
        "Boolean",
        "Number",
        "Object",
        "B"
    ),
    (
        "What is the result of typeof 'Hello'?",
        "number",
        "boolean",
        "string",
        "object",
        "C"
    ),
    (
        "Which symbol is used for a single-line comment?",
        "<!--",
        "//",
        "##",
        "**",
        "B"
    ),
    (
        "Which statement is used for conditional execution?",
        "if",
        "repeat",
        "loop",
        "define",
        "A"
    ),
    (
        "Which loop executes while a condition is true?",
        "if",
        "while",
        "switch",
        "case",
        "B"
    ),
    (
        "Which keyword is used to define a function?",
        "func",
        "function",
        "method",
        "define",
        "B"
    ),
    (
        "Which brackets are used to create an array?",
        "{}",
        "()",
        "[]",
        "<>",
        "C"
    ),
    (
        "Which method adds an element to the end of an array?",
        "pop()",
        "shift()",
        "push()",
        "remove()",
        "C"
    ),
    (
        "Which method removes the last element of an array?",
        "push()",
        "pop()",
        "unshift()",
        "join()",
        "B"
    ),
    (
        "Which keyword is used to create a class?",
        "object",
        "class",
        "struct",
        "type",
        "B"
    ),
    (
        "Which method selects an HTML element by its ID?",
        "getElementById()",
        "getElementsByClass()",
        "selectId()",
        "findElement()",
        "A"
    ),
    (
        "Which method converts a JSON string into a JavaScript object?",
        "JSON.stringify()",
        "JSON.parse()",
        "JSON.convert()",
        "JSON.object()",
        "B"
    ),
    (
        "Which keyword is used to handle exceptions?",
        "catch",
        "error",
        "try",
        "throwing",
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

print("JavaScript quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
