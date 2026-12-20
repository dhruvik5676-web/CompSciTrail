
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=12)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Pandas Basic Assessment",
    defaults={
        "description": "Test your knowledge of Pandas Series, DataFrames, data cleaning, filtering, and analysis.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    ("What is Pandas?",
     "A Python library for data manipulation and analysis",
     "A web framework", "A database", "An operating system", "A"),

    ("Which statement imports Pandas?",
     "import pandas", "include pandas", "using pandas", "load pandas", "A"),

    ("What is the common alias for Pandas?",
     "pd", "pn", "pds", "py", "A"),

    ("Which Pandas structure represents a one-dimensional labeled array?",
     "DataFrame", "Series", "Matrix", "Table", "B"),

    ("Which Pandas structure represents two-dimensional tabular data?",
     "Series", "Tuple", "DataFrame", "List", "C"),

    ("Which function reads a CSV file?",
     "pd.open_csv()", "pd.read_csv()", "pd.load_csv()", "pd.csv_read()", "B"),

    ("Which function displays the first five rows by default?",
     "tail()", "show()", "head()", "first()", "C"),

    ("Which function displays the last five rows by default?",
     "head()", "tail()", "last()", "bottom()", "B"),

    ("Which attribute returns the number of rows and columns?",
     "size", "shape", "columns", "index", "B"),

    ("Which attribute returns column names?",
     "columns", "names", "labels_only", "fields", "A"),

    ("Which method provides summary statistics?",
     "summary()", "describe()", "statistics()", "info_stats()", "B"),

    ("Which method identifies missing values?",
     "isnull()", "findnull()", "missing()", "empty()", "A"),

    ("Which method removes rows containing missing values by default?",
     "remove_null()", "dropna()", "delete_missing()", "clearna()", "B"),

    ("Which method fills missing values?",
     "fillna()", "replace_empty()", "addna()", "fixnull()", "A"),

    ("Which method removes duplicate rows?",
     "remove_duplicates()", "drop_duplicates()", "delete_repeat()", "unique_rows()", "B"),

    ("Which method sorts a DataFrame by column values?",
     "sort_values()", "order_rows()", "arrange()", "sort_index_only()", "A"),

    ("Which method selects rows based on label?",
     "iloc[]", "loc[]", "select[]", "position[]", "B"),

    ("Which accessor selects rows by integer position?",
     "loc[]", "iloc[]", "label[]", "atlabel[]", "B"),

    ("Which method combines DataFrames vertically or horizontally?",
     "merge()", "concat()", "join_only()", "combine_rows()", "B"),

    ("Which function writes a DataFrame to a CSV file?",
     "to_csv()", "write_csv()", "save_csv()", "export_csv()", "A"),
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

print("\nPandas quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", len(questions))
print("Duration: 30 minutes")
print("Passing mark: 60%")
print("Published:", quiz.is_published)
