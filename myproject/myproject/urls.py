from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('app1.urls')),
    path('categories/', include('app2.urls')),
]
