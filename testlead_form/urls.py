# forms/urls.py
from rest_framework.routers import DefaultRouter
from testlead_form.views import StudentFormViewSet

router = DefaultRouter()
router.register('form', StudentFormViewSet, basename='student-form')
urlpatterns = router.urls
