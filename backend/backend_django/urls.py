from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import upload_csv_api, analysis_history_api, download_summary_pdf_view


urlpatterns = [
    path('admin/', admin.site.urls),
    path("upload/", upload_csv_api),
    path("history/", analysis_history_api),
    path("summary-pdf/<int:analysis_id>/",download_summary_pdf_view),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh')
]
