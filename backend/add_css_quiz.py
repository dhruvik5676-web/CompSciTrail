
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=6)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="CSS – Basic Assessment",
    defaults={
        "description": "Test your knowledge of CSS fundamentals, selectors, colors, backgrounds, fonts, box model, display, positioning, flexbox, grid and responsive design.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "What does CSS stand for?",
        "Computer Style Sheets",
        "Cascading Style Sheets",
        "Creative Style System",
        "Colorful Style Sheets",
        "B"
    ),
    (
        "Which HTML tag is used to link an external CSS file?",
        "<style>",
        "<css>",
        "<link>",
        "<script>",
        "C"
    ),
    (
        "Which HTML attribute can contain inline CSS?",
        "class",
        "style",
        "css",
        "design",
        "B"
    ),
    (
        "Which symbol is used for a class selector?",
        "#",
        ".",
        "*",
        "@",
        "B"
    ),
    (
        "Which symbol is used for an ID selector?",
        ".",
        "#",
        "*",
        "&",
        "B"
    ),
    (
        "Which property changes the text color?",
        "font-color",
        "text-color",
        "color",
        "background-color",
        "C"
    ),
    (
        "Which property changes the background color?",
        "color",
        "background-color",
        "bg-color",
        "background-style",
        "B"
    ),
    (
        "Which property changes the font size?",
        "font-style",
        "text-size",
        "font-size",
        "size",
        "C"
    ),
    (
        "Which property makes text bold?",
        "font-weight",
        "font-style",
        "text-bold",
        "text-weight",
        "A"
    ),
    (
        "Which property controls space inside an element's border?",
        "margin",
        "padding",
        "spacing",
        "border-spacing",
        "B"
    ),
    (
        "Which property controls space outside an element's border?",
        "padding",
        "spacing",
        "margin",
        "outline",
        "C"
    ),
    (
        "Which property adds a border around an element?",
        "outline-style",
        "border",
        "box",
        "frame",
        "B"
    ),
    (
        "Which CSS value hides an element and removes its layout space?",
        "visibility: hidden",
        "opacity: 0",
        "display: none",
        "position: hidden",
        "C"
    ),
    (
        "Which display value enables Flexbox?",
        "display: block",
        "display: flex",
        "display: inline",
        "display: grid",
        "B"
    ),
    (
        "Which property aligns flex items along the main axis?",
        "align-items",
        "justify-content",
        "text-align",
        "vertical-align",
        "B"
    ),
    (
        "Which property aligns flex items along the cross axis?",
        "justify-content",
        "align-items",
        "float",
        "position",
        "B"
    ),
    (
        "Which position value keeps an element fixed relative to the viewport?",
        "static",
        "relative",
        "absolute",
        "fixed",
        "D"
    ),
    (
        "Which property controls the stacking order of positioned elements?",
        "z-index",
        "stack-order",
        "layer",
        "order",
        "A"
    ),
    (
        "Which CSS feature is commonly used for responsive design?",
        "Media queries",
        "Text formatting",
        "Font family",
        "Border radius",
        "A"
    ),
    (
        "Which property rounds the corners of an element?",
        "corner",
        "border-style",
        "border-radius",
        "round-edge",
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

print("CSS quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
