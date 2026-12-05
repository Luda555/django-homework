
from django.urls import path
from . import views

urlpatterns = [
    path("api/issues/", views.IssueListCreateAPIView.as_view(), name="api_issues"),
    path("issues/", views.issue_list, name="issue_list"),
    path("issues/create/", views.issue_create, name="issue_create"),
    path("issues/<int:issue_id>/", views.issue_detail, name="issue_detail"),
    path("issues/<int:issue_id>/edit/", views.issue_update, name="issue_update"),
    path("issues/<int:issue_id>/delete/", views.issue_delete, name="issue_delete"),
    path("issues/<int:issue_id>/comment/", views.comment_create, name="comment_create"),
    path("register/", views.register, name="register"),
    path("profile/", views.profile, name="profile"),
]
