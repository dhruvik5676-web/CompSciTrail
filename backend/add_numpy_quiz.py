
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=11)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="NumPy Basic Assessment",
    defaults={
        "description": "Test your knowledge of NumPy arrays, operations, indexing, and mathematical functions.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    ("What is NumPy?",
     "A Python library for numerical computing",
     "A web framework",
     "A database",
     "A text editor", "A"),

    ("Which statement imports NumPy?",
     "import numpy",
     "include numpy",
     "using numpy",
     "load numpy", "A"),

    ("What is the common alias for NumPy?",
     "np", "num", "npy", "numpy1", "A"),

    ("Which function creates a NumPy array?",
     "np.list()", "np.array()", "np.create()", "np.make()", "B"),

    ("Which attribute returns the dimensions of an array?",
     "size", "shape", "length", "dimension", "B"),

    ("Which attribute returns the number of elements?",
     "size", "shape", "ndim", "dtype", "A"),

    ("Which attribute returns the number of dimensions?",
     "shape", "size", "ndim", "count", "C"),

    ("Which function creates an array of zeros?",
     "np.empty()", "np.zeros()", "np.null()", "np.blank()", "B"),

    ("Which function creates an array of ones?",
     "np.ones()", "np.one()", "np.fullone()", "np.single()", "A"),

    ("Which function creates a sequence of numbers?",
     "np.range()", "np.sequence()", "np.arange()", "np.series()", "C"),

    ("What does np.arange(1, 5) produce?",
     "[1, 2, 3, 4]", "[1, 2, 3, 4, 5]",
     "[0, 1, 2, 3, 4]", "[2, 3, 4, 5]", "A"),

    ("Which function generates evenly spaced values?",
     "np.arange()", "np.linspace()", "np.space()", "np.interval()", "B"),

    ("Which operator performs element-wise addition?",
     "+", "add only()", "append()", "join()", "A"),

    ("Which function calculates the mean?",
     "np.average_only()", "np.mean()", "np.middle()", "np.center()", "B"),

    ("Which function calculates the median?",
     "np.middle()", "np.mean()", "np.median()", "np.mode()", "C"),

    ("Which function calculates the sum?",
     "np.total()", "np.sum()", "np.addall()", "np.count()", "B"),

    ("Which function finds the maximum value?",
     "np.max()", "np.high()", "np.maximum_value()", "np.top()", "A"),

    ("Which function reshapes an array?",
     "np.change()", "np.reshape()", "np.resize_shape()", "np.rebuild()", "B"),

    ("What is the default indexing position of the first element?",
     "1", "-1", "0", "2", "C"),

    ("Which attribute tells the data type of array elements?",
     "type", "dtype", "kind_of", "data", "B"),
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

print("\nNumPy quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", len(questions))
print("Duration: 30 minutes")
print("Passing mark: 60%")
print("Published:", quiz.is_published)
