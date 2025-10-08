from django.contrib import admin
from django.urls import path
from api.views import CBV
urlpatterns = [
    path('admin/', admin.site.urls),
    path('all/',CBV.as_view(),name='all'),
    path('all/<int:pk>/',CBV.as_view(),name='all'),
]
