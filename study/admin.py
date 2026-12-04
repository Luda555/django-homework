
from django.contrib import admin
from .models import Issue, Comment


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "issue_type", "priority", "status", "author", "assigned_to", "deadline")
    search_fields = ("title", "description")
    list_filter = ("issue_type", "priority", "status")
    ordering = ("id",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "issue", "author", "created_at")
    search_fields = ("content", "issue__title")
    list_filter = ("created_at",)
    ordering = ("-created_at",)


admin.site.site_header = "Task & Bug Manager"
admin.site.site_title = "Task & Bug Manager Admin"
admin.site.index_title = "Project Administration"

