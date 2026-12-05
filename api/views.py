from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from study.models import Issue, Comment, Tag
from study.serializers import IssueSerializer, CommentSerializer, TagSerializer


class IssueViewSet(viewsets.ModelViewSet):
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer

    def get_queryset(self):
        queryset = Issue.objects.all()
        issue_status = self.request.query_params.get("status")

        if issue_status:
            queryset = queryset.filter(status=issue_status)

        return queryset

    def perform_create(self, serializer):
        author = self.request.user if self.request.user.is_authenticated else None
        serializer.save(author=author)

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
