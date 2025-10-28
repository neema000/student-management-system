from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView


urlpatterns = [
    path('', RedirectView.as_view(url='/login/')),

    path('admin/', admin.site.urls),

    # Authentication (login, logout, dashboard)
    path('', include('accounts.urls')),

    # Student management routes
    path('students/', include('students.urls')),
]
