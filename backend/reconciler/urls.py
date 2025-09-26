from django.urls import path
from .views import health, upload_and_reconcile, upload_page, download_result

urlpatterns = [
    path("health/", health),
    path("upload/", upload_and_reconcile),
    path("download/", download_result),
    path("upload-page/", upload_page),
]
