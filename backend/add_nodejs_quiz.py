
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=7)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Node.js – Basic Assessment",
    defaults={
        "description": "Test your knowledge of Node.js fundamentals, modules, npm, file system, events, HTTP server, asynchronous programming and Express basics.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "What is Node.js?",
        "A JavaScript framework",
        "A JavaScript runtime environment",
        "A database",
        "A CSS library",
        "B"
    ),
    (
        "Which JavaScript engine does Node.js use?",
        "SpiderMonkey",
        "V8",
        "JavaScriptCore",
        "Chakra",
        "B"
    ),
    (
        "Who originally created Node.js?",
        "Brendan Eich",
        "Ryan Dahl",
        "James Gosling",
        "Mark Zuckerberg",
        "B"
    ),
    (
        "Which command checks the installed Node.js version?",
        "node --version",
        "node install",
        "npm version-node",
        "node start",
        "A"
    ),
    (
        "What is npm?",
        "Node Package Manager",
        "New Programming Method",
        "Node Process Manager",
        "Network Package Module",
        "A"
    ),
    (
        "Which command initializes a new Node.js project?",
        "node create",
        "npm init",
        "npm start",
        "node install",
        "B"
    ),
    (
        "Which file commonly stores project dependencies and scripts?",
        "index.html",
        "package.json",
        "node.config",
        "server.txt",
        "B"
    ),
    (
        "Which method imports a module using CommonJS?",
        "include()",
        "require()",
        "importFile()",
        "loadModule()",
        "B"
    ),
    (
        "Which object is used to export values in CommonJS?",
        "module.exports",
        "node.exports",
        "export.node",
        "require.exports",
        "A"
    ),
    (
        "Which built-in module is used to work with files?",
        "http",
        "fs",
        "path",
        "url",
        "B"
    ),
    (
        "Which method reads a file asynchronously in Node.js?",
        "fs.readFile()",
        "fs.openSync()",
        "fs.writeFileSync()",
        "fs.close()",
        "A"
    ),
    (
        "Which built-in module is used to create an HTTP server?",
        "fs",
        "path",
        "http",
        "os",
        "C"
    ),
    (
        "Which method starts an HTTP server listening for requests?",
        "start()",
        "listen()",
        "run()",
        "connect()",
        "B"
    ),
    (
        "Which object represents the current Node.js process?",
        "window",
        "document",
        "process",
        "browser",
        "C"
    ),
    (
        "Which global function schedules a callback after a delay?",
        "setTimeout()",
        "delay()",
        "wait()",
        "pause()",
        "A"
    ),
    (
        "What does asynchronous programming allow?",
        "Only one operation forever",
        "Operations to progress without blocking the main execution flow",
        "Automatic database creation",
        "CSS styling",
        "B"
    ),
    (
        "Which object represents the eventual result of an asynchronous operation?",
        "Promise",
        "Array",
        "String",
        "Buffer",
        "A"
    ),
    (
        "Which keyword waits for a Promise inside an async function?",
        "wait",
        "await",
        "pause",
        "hold",
        "B"
    ),
    (
        "What is Express.js?",
        "A database engine",
        "A web framework for Node.js",
        "A JavaScript compiler",
        "An operating system",
        "B"
    ),
    (
        "Which command commonly installs Express in a project?",
        "npm install express",
        "node express install",
        "npm create express",
        "node add express",
        "A"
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

print("Node.js quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
