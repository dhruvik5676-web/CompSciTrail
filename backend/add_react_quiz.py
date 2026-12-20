
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=8)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="React JS – Basic Assessment",
    defaults={
        "description": "Test your knowledge of React fundamentals, components, JSX, props, state, events, hooks, lists, forms and React rendering.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    (
        "What is React?",
        "A database",
        "A JavaScript library for building user interfaces",
        "A programming language",
        "An operating system",
        "B"
    ),
    (
        "Who developed React?",
        "Google",
        "Microsoft",
        "Facebook (now Meta)",
        "Apple",
        "C"
    ),
    (
        "Which language is primarily used with React?",
        "Python",
        "Java",
        "JavaScript",
        "C++",
        "C"
    ),
    (
        "What is JSX?",
        "A database query language",
        "A syntax extension for JavaScript",
        "A CSS framework",
        "A server",
        "B"
    ),
    (
        "Which method is commonly used to create a React application with Vite?",
        "npm create vite@latest",
        "python create react",
        "react install",
        "node start react",
        "A"
    ),
    (
        "What is a React component?",
        "A reusable piece of UI",
        "A database table",
        "A CSS property",
        "A browser",
        "A"
    ),
    (
        "Which naming convention is commonly used for React component names?",
        "lowercase",
        "UPPERCASE",
        "PascalCase",
        "snake_case",
        "C"
    ),
    (
        "What are props in React?",
        "Internal database records",
        "Inputs passed from parent to child components",
        "CSS styles only",
        "Browser events",
        "B"
    ),
    (
        "What is state in React?",
        "Data that a component can manage and update",
        "A permanent HTML element",
        "A CSS selector",
        "A database connection",
        "A"
    ),
    (
        "Which hook is used to manage state in a functional component?",
        "useEffect",
        "useState",
        "useContext",
        "useRef",
        "B"
    ),
    (
        "Which hook is commonly used for side effects?",
        "useState",
        "useMemo",
        "useEffect",
        "useId",
        "C"
    ),
    (
        "How do you pass data from a parent component to a child component?",
        "Using props",
        "Using CSS",
        "Using HTML comments",
        "Using console.log",
        "A"
    ),
    (
        "Which attribute is used to provide a unique identity to list elements?",
        "id",
        "key",
        "class",
        "name",
        "B"
    ),
    (
        "How are click events handled in JSX?",
        "onclick",
        "onClick",
        "clickEvent",
        "on-click",
        "B"
    ),
    (
        "What is the purpose of React fragments?",
        "To add extra CSS",
        "To group elements without adding an extra DOM element",
        "To create a database",
        "To stop rendering",
        "B"
    ),
    (
        "Which command commonly starts a Vite development server?",
        "npm run dev",
        "npm run build",
        "npm install react",
        "node create",
        "A"
    ),
    (
        "What is the Virtual DOM?",
        "A lightweight representation of the DOM",
        "A database",
        "A CSS file",
        "A browser extension",
        "A"
    ),
    (
        "What is the purpose of useContext?",
        "To manage CSS animations",
        "To access context values in a component",
        "To create HTML tables",
        "To install packages",
        "B"
    ),
    (
        "Which hook can store a mutable value without triggering a re-render when changed?",
        "useState",
        "useEffect",
        "useRef",
        "useContext",
        "C"
    ),
    (
        "What is conditional rendering in React?",
        "Displaying UI based on a condition",
        "Creating a database",
        "Changing the operating system",
        "Installing React",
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

print("React JS quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", quiz.questions.count())
print("Published:", quiz.is_published)
