
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import IssueSerializer
from drf_spectacular.utils import extend_schema

from .models import Issue, Comment
from .forms import IssueForm, CommentForm


def issue_list(request):
    issues = Issue.objects.all()

    status = request.GET.get("status")
    search = request.GET.get("search")

    if status:
        issues = issues.filter(status=status)

    if search:
        issues = issues.filter(title__icontains=search)

    return render(request, "study/issue_list.html", {
        "issues": issues,
    })


def issue_detail(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)
    comments = issue.comments.all()
    form = CommentForm()

    return render(request, "study/issue_detail.html", {
        "issue": issue,
        "comments": comments,
        "form": form,
    })


@login_required
def issue_create(request):
    form = IssueForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        issue = form.save(commit=False)
        issue.author = request.user
        issue.save()

        messages.success(request, "Задачу успішно створено!")
        return redirect("issue_list")

    return render(request, "study/issue_form.html", {
        "form": form,
    })


@login_required
def issue_update(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    if issue.author != request.user and not request.user.is_staff:
        return redirect("issue_list")

    form = IssueForm(request.POST or None, instance=issue)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Задачу оновлено!")
        return redirect("issue_detail", issue_id=issue.id)

    return render(request, "study/issue_form.html", {
        "form": form,
        "issue": issue,
    })


@login_required
def issue_delete(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    if issue.author != request.user:
        raise PermissionDenied("Доступ заборонено.")

    if request.method == "POST":
        issue.delete()
        messages.success(request, "Задачу видалено!")
        return redirect("issue_list")

    return render(request, "study/issue_confirm_delete.html", {
        "issue": issue,
    })


@login_required
def comment_create(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == "POST":
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.issue = issue
            comment.author = request.user
            comment.save()

            messages.success(request, "Коментар додано!")

    return redirect("issue_detail", issue_id=issue.id)

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {
        "form": form
    })


@login_required
def profile(request):
    return render(request, "study/profile.html")


class IssueListCreateAPIView(APIView):

    @extend_schema(responses=IssueSerializer(many=True))
    def get(self, request):
        issues = Issue.objects.all()
        serializer = IssueSerializer(issues, many=True)
        return Response(serializer.data)

    @extend_schema(
        request=IssueSerializer,
        responses={201: IssueSerializer}
    )
    def post(self, request):
        serializer = IssueSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)