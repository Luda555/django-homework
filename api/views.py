from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .permissions import IsIssueAuthor

from study.models import Issue, Comment, Tag
from study.serializers import IssueSerializer, CommentSerializer, TagSerializer


class IssueViewSet(viewsets.ModelViewSet):
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer
    permission_classes = [IsAuthenticated, IsIssueAuthor]

    def get_queryset(self):
        queryset = Issue.objects.filter(author=self.request.user)
        issue_status = self.request.query_params.get("status")

        if issue_status:
            queryset = queryset.filter(status=issue_status)

        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=["post"])
    def close(self, request, pk=None):
        issue = self.get_object()
        issue.status = "closed"
        issue.save()

        return Response({"message": "Issue closed successfully"})
    
class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
