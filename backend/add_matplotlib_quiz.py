
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=13)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Matplotlib Basic Assessment",
    defaults={
        "description": "Test your knowledge of Matplotlib plotting, charts, labels, legends, and customization.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    ("What is Matplotlib?",
     "A Python library for data visualization",
     "A database", "A web framework", "An operating system", "A"),

    ("Which module is commonly used for plotting in Matplotlib?",
     "matplotlib.graph", "matplotlib.pyplot",
     "matplotlib.plot", "matplotlib.chart", "B"),

    ("What is the common alias for pyplot?",
     "plt", "mp", "py", "plot", "A"),

    ("Which function creates a line chart?",
     "plt.bar()", "plt.plot()", "plt.pie()", "plt.hist()", "B"),

    ("Which function creates a bar chart?",
     "plt.line()", "plt.scatter()", "plt.bar()", "plt.hist()", "C"),

    ("Which function creates a scatter plot?",
     "plt.scatter()", "plt.point()", "plt.dot()", "plt.plotbar()", "A"),

    ("Which function creates a pie chart?",
     "plt.pie()", "plt.circle()", "plt.chart()", "plt.round()", "A"),

    ("Which function creates a histogram?",
     "plt.hist()", "plt.bar()", "plt.count()", "plt.distribution()", "A"),

    ("Which function displays the plot?",
     "plt.show()", "plt.display()", "plt.open()", "plt.view()", "A"),

    ("Which function adds a title to a plot?",
     "plt.heading()", "plt.title()", "plt.name()", "plt.caption()", "B"),

    ("Which function labels the x-axis?",
     "plt.xlabel()", "plt.xname()", "plt.labelx()", "plt.axisx()", "A"),

    ("Which function labels the y-axis?",
     "plt.ylabel()", "plt.yname()", "plt.labely()", "plt.axisy()", "A"),

    ("Which function adds a legend?",
     "plt.key()", "plt.legend()", "plt.label()", "plt.description()", "B"),

    ("Which function adds grid lines?",
     "plt.grid()", "plt.lines()", "plt.background()", "plt.mesh()", "A"),

    ("Which function saves a plot to a file?",
     "plt.export()", "plt.save()", "plt.savefig()", "plt.write()", "C"),

    ("Which argument specifies the color of a line?",
     "colour", "color", "linecoloronly", "paint", "B"),

    ("Which argument specifies line style?",
     "style", "linestyle", "lineformat", "pattern", "B"),

    ("Which function creates multiple subplots?",
     "plt.multiplot()", "plt.subplots()", "plt.many()", "plt.gridplot()", "B"),

    ("Which function sets the figure size?",
     "plt.figure(figsize=(8, 5))",
     "plt.size(8, 5)", "plt.resize(8, 5)", "plt.canvas(8, 5)", "A"),

    ("Which function clears the current figure?",
     "plt.clean()", "plt.clear()", "plt.clf()", "plt.remove()", "C"),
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

print("\nMatplotlib quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", len(questions))
print("Duration: 30 minutes")
print("Passing mark: 60%")
print("Published:", quiz.is_published)
