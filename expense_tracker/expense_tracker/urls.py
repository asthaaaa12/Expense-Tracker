from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This now correctly includes the urls from your 'tracker' app
    path('', include('tracker.urls')),
]
