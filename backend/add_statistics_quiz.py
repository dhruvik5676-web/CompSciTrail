
from apps.curriculum.models import Course
from apps.assessments.models import Quiz, Question

course = Course.objects.get(id=15)

quiz, created = Quiz.objects.update_or_create(
    course=course,
    title="Statistics for Data Science Basic Assessment",
    defaults={
        "description": "Test your understanding of descriptive statistics, probability, distributions, correlation, sampling, and hypothesis testing.",
        "duration_minutes": 30,
        "pass_mark": 60,
        "is_published": False,
    }
)

questions = [
    ("What is statistics?",
     "The science of collecting, analyzing, interpreting, and presenting data",
     "A programming language", "A database system", "A web framework", "A"),

    ("What is the mean of 2, 4, 6, 8, 10?",
     "4", "5", "6", "8", "C"),

    ("What is the median of 3, 5, 7, 9, 11?",
     "5", "7", "9", "11", "B"),

    ("Which measure represents the most frequently occurring value?",
     "Mean", "Median", "Mode", "Range", "C"),

    ("What is the range of 5, 10, 15, 20?",
     "10", "15", "20", "25", "B"),

    ("What does standard deviation measure?",
     "Central value", "Spread of data around the mean",
     "Most frequent value", "Number of observations", "B"),

    ("What is the probability of getting a head when tossing a fair coin?",
     "0", "0.25", "0.5", "1", "C"),

    ("What is the sum of all probabilities in a probability distribution?",
     "0", "0.5", "1", "100", "C"),

    ("Which distribution is commonly used to model the number of successes in fixed independent trials?",
     "Normal distribution", "Binomial distribution",
     "Uniform distribution", "Exponential distribution", "B"),

    ("What is the shape of a normal distribution?",
     "U-shaped", "Bell-shaped", "Straight line", "Random shape", "B"),

    ("In a normal distribution, mean, median, and mode are:",
     "All different", "Approximately zero",
     "Equal", "Always negative", "C"),

    ("What does correlation measure?",
     "Causal relationship", "Strength and direction of association",
     "Data size", "Data frequency", "B"),

    ("What is the possible range of Pearson's correlation coefficient?",
     "0 to 1", "-1 to +1", "-10 to +10", "0 to 100", "B"),

    ("What does a correlation coefficient of +1 indicate?",
     "Perfect positive linear correlation",
     "No correlation", "Perfect negative correlation",
     "Weak correlation", "A"),

    ("What is a population in statistics?",
     "A subset of data", "The entire group being studied",
     "Only numerical data", "A graph", "B"),

    ("What is a sample?",
     "The entire population", "A selected subset of a population",
     "A probability value", "A data type", "B"),

    ("What is hypothesis testing used for?",
     "To test a claim using sample evidence",
     "To delete data", "To create databases",
     "To sort observations", "A"),

    ("What does a p-value represent?",
     "Probability of observing results at least as extreme as those obtained, assuming the null hypothesis is true",
     "Probability that the alternative hypothesis is true",
     "The sample mean", "The standard deviation", "A"),

    ("What is the null hypothesis?",
     "A statement of no effect or no difference",
     "A statement always accepted",
     "A sample statistic", "A data visualization", "A"),

    ("What is an outlier?",
     "The average value", "An unusually distant observation",
     "The middle value", "The most common value", "B"),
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

print("\nStatistics quiz created/updated successfully!")
print("Course:", course.title)
print("Quiz:", quiz.title)
print("Questions:", len(questions))
print("Duration: 30 minutes")
print("Passing mark: 60%")
print("Published:", quiz.is_published)
