
from django import forms
from .models import Issue, Comment


class IssueForm(forms.ModelForm):

    class Meta:
        model = Issue
        fields = [
            "title",
            "description",
            "issue_type",
            "priority",
            "status",
            "assigned_to",
            "deadline",
        ]

        widgets = {
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_title(self):
        title = self.cleaned_data.get("title")

        if len(title) < 3:
            raise forms.ValidationError(
                "Назва повинна містити щонайменше 3 символи"
            )

        return title

    def clean_deadline(self):
        from datetime import date

        deadline = self.cleaned_data.get("deadline")

        if deadline and deadline < date.today():
            raise forms.ValidationError(
                "Дедлайн не може бути в минулому"
            )

        return deadline


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ["content"]
