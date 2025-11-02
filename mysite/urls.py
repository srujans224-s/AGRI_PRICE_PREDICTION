from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('predict/', include('myapp.urls')),
    path('', lambda request: redirect('predict/')),  # 👈 redirect root URL to predict page
]
