
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import JobViewSet, ApplicationViewSet

router = DefaultRouter()
router.register(r'jobs', JobViewSet)
router.register(r'applications', ApplicationViewSet)
#router.register(r'employers', EmployerViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
