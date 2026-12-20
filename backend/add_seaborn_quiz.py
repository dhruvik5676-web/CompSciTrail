
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=14)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Seaborn Basic Assessment",
    defaults={
        "description": "Test your knowledge of Seaborn plots, statistical visualization, themes, and dataset visualization.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    ("What is Seaborn?",
     "A Python library for statistical data visualization",
     "A database", "A web framework", "An operating system", "A"),

    ("Seaborn is built on top of which library?",
     "NumPy", "Matplotlib", "Pandas", "SciPy", "B"),

    ("Which statement imports Seaborn?",
     "import seaborn", "include seaborn",
     "using seaborn", "load seaborn", "A"),

    ("What is the commonly used alias for Seaborn?",
     "sns", "sb", "sea", "sn", "A"),

    ("Which function creates a scatter plot?",
     "sns.barplot()", "sns.scatterplot()",
     "sns.histplot()", "sns.boxplot()", "B"),

    ("Which function creates a histogram?",
     "sns.histplot()", "sns.lineplot()",
     "sns.countplot()", "sns.heatmap()", "A"),

    ("Which function creates a bar plot?",
     "sns.barplot()", "sns.pieplot()",
     "sns.lineplot()", "sns.histplot()", "A"),

    ("Which function creates a box plot?",
     "sns.boxplot()", "sns.barplot()",
     "sns.scatterplot()", "sns.jointplot()", "A"),

    ("Which function creates a heatmap?",
     "sns.matrix()", "sns.heatmap()",
     "sns.colorplot()", "sns.gridplot()", "B"),

    ("Which function creates a count plot?",
     "sns.countplot()", "sns.totalplot()",
     "sns.numberplot()", "sns.valueplot()", "A"),

    ("Which function creates a line plot?",
     "sns.lineplot()", "sns.plotline()",
     "sns.graph()", "sns.trend()", "A"),

    ("Which function displays pairwise relationships between variables?",
     "sns.pairplot()", "sns.multiplot()",
     "sns.relationship()", "sns.gridplot()", "A"),

    ("Which function changes the overall visual theme?",
     "sns.set_theme()", "sns.change_theme()",
     "sns.style()", "sns.design()", "A"),

    ("Which function creates a joint distribution plot?",
     "sns.jointplot()", "sns.pairplot()",
     "sns.boxplot()", "sns.countplot()", "A"),

    ("Which argument specifies the x-axis variable in many Seaborn functions?",
     "x", "xaxis", "horizontal", "column_x", "A"),

    ("Which argument specifies the y-axis variable?",
     "y", "yaxis", "vertical", "column_y", "A"),

    ("Which parameter commonly specifies a grouping variable by color?",
     "group", "hue", "colorby", "category", "B"),

    ("Which function creates a violin plot?",
     "sns.violinplot()", "sns.voiceplot()",
     "sns.densitybox()", "sns.distribution()", "A"),

    ("Which function creates a categorical count visualization?",
     "sns.countplot()", "sns.lineplot()",
     "sns.heatmap()", "sns.kdeplot()", "A"),

    ("Which function can visualize a kernel density estimate?",
     "sns.kdeplot()", "sns.boxplot()",
     "sns.barplot()", "sns.countplot()", "A"),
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

print("\nSeaborn quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", len(questions))
print("Duration: 30 minutes")
print("Passing mark: 60%")
print("Published:", quiz.is_published)
