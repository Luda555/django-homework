
from django.db import models
from django.conf import settings


class Issue(models.Model):
    ISSUE_TYPES = [
        ("task", "Завдання"),
        ("bug", "Помилка"),
    ]

    PRIORITIES = [
        ("low", "Низький"),
        ("medium", "Середній"),
        ("high", "Високий"),
    ]

    STATUSES = [
        ("open", "Відкрито"),
        ("in_progress", "У процесі"),
        ("closed", "Закрито"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    issue_type = models.CharField(max_length=20, choices=ISSUE_TYPES, default="task")
    priority = models.CharField(max_length=20, choices=PRIORITIES, default="medium")
    status = models.CharField(max_length=20, choices=STATUSES, default="open")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_issues"
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_issues"
    )
    deadline = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name="comments"
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment for {self.issue.title}"

class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name

