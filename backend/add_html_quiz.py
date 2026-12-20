
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=5)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="HTML – Basic Assessment",
    defaults={
        "description": "Test your knowledge of HTML fundamentals, document structure, elements, attributes, headings, links, images, lists, tables, forms and semantic HTML.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "What does HTML stand for?",
        "Hyper Text Markup Language",
        "High Text Machine Language",
        "Hyper Transfer Markup Language",
        "Home Tool Markup Language",
        "A"
    ),
    (
        "Which tag defines the main heading in HTML?",
        "<heading>",
        "<h1>",
        "<head>",
        "<title>",
        "B"
    ),
    (
        "Which tag is used to create a paragraph?",
        "<p>",
        "<para>",
        "<text>",
        "<paragraph>",
        "A"
    ),
    (
        "Which tag creates a hyperlink?",
        "<link>",
        "<href>",
        "<a>",
        "<url>",
        "C"
    ),
    (
        "Which attribute specifies the destination of a hyperlink?",
        "src",
        "href",
        "link",
        "target",
        "B"
    ),
    (
        "Which tag is used to display an image?",
        "<picture>",
        "<img>",
        "<image>",
        "<src>",
        "B"
    ),
    (
        "Which attribute provides alternative text for an image?",
        "title",
        "src",
        "alt",
        "name",
        "C"
    ),
    (
        "Which tag creates an unordered list?",
        "<ol>",
        "<ul>",
        "<li>",
        "<list>",
        "B"
    ),
    (
        "Which tag creates a list item?",
        "<item>",
        "<list>",
        "<li>",
        "<ul>",
        "C"
    ),
    (
        "Which tag creates a table row?",
        "<td>",
        "<th>",
        "<tr>",
        "<table-row>",
        "C"
    ),
    (
        "Which tag creates a table header cell?",
        "<td>",
        "<th>",
        "<tr>",
        "<thead>",
        "B"
    ),
    (
        "Which tag is used to create an HTML form?",
        "<input>",
        "<form>",
        "<fieldset>",
        "<label>",
        "B"
    ),
    (
        "Which input type is used for passwords?",
        "text",
        "hidden",
        "password",
        "secure",
        "C"
    ),
    (
        "Which attribute makes an input field compulsory?",
        "required",
        "validate",
        "must",
        "mandatory",
        "A"
    ),
    (
        "Which tag defines the document title shown in the browser tab?",
        "<header>",
        "<title>",
        "<h1>",
        "<meta>",
        "B"
    ),
    (
        "Which tag contains metadata and document information?",
        "<body>",
        "<main>",
        "<head>",
        "<footer>",
        "C"
    ),
    (
        "Which HTML element represents the main content of a page?",
        "<main>",
        "<aside>",
        "<nav>",
        "<small>",
        "A"
    ),
    (
        "Which tag is used to insert a line break?",
        "<break>",
        "<lb>",
        "<br>",
        "<newline>",
        "C"
    ),
    (
        "Which attribute uniquely identifies an HTML element?",
        "class",
        "id",
        "style",
        "type",
        "B"
    ),
    (
        "Which declaration specifies HTML5?",
        "<html5>",
        "<doctype html>",
        "<!DOCTYPE html>",
        "<version=5>",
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

print("HTML quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
