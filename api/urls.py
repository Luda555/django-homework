from rest_framework.routers import DefaultRouter
from .views import IssueViewSet, CommentViewSet, TagViewSet

router = DefaultRouter()

router.register("issues", IssueViewSet)
router.register("comments", CommentViewSet)
router.register("tags", TagViewSet)

urlpatterns = router.urls