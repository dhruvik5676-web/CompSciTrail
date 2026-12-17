
import re
from django.utils.text import slugify

from apps.curriculum.models import Tag


# Topic keywords
TAG_KEYWORDS = {
    "Python": ["python", "variables", "loops", "functions"],
    "Django": ["django", "models", "views", "templates"],
    "JavaScript": ["javascript", "js", "dom"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "bootstrap", "tailwind"],
    "SQL": ["sql", "sqlite", "database", "postgresql"],
    "Java": ["java", "jvm"],
    "C Programming": ["c programming", "pointers"],
    "Machine Learning": ["machine learning", "ml"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "Data Science": ["data science", "pandas", "numpy"],
    "Web Development": ["web development", "frontend", "backend"],
}


def generate_tags(text):
    """
    Detect programming topics and create matching tags.
    """

    text = text.lower()
    detected_tags = []

    for tag_name, keywords in TAG_KEYWORDS.items():

        for keyword in keywords:

            pattern = r"\b" + re.escape(keyword.lower()) + r"\b"

            if re.search(pattern, text):

                tag, created = Tag.objects.get_or_create(
                    slug=slugify(tag_name),
                    defaults={"name": tag_name}
                )

                detected_tags.append(tag)
                break

    return detected_tags


def tag_course(course):
    """
    Automatically generate tags for a course.
    """

    text = (
        course.title + " " +
        course.description
    )

    tags = generate_tags(text)

    course.tags.add(*tags)

    return tags


def tag_lesson(lesson):
    """
    Automatically generate tags for a lesson.
    """

    text = (
        lesson.title + " " +
        lesson.description + " " +
        lesson.content
    )

    tags = generate_tags(text)

    lesson.tags.add(*tags)

    return tags
