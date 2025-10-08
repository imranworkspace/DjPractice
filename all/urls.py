from django.contrib import admin
from django.urls import path
from api.views import fbv_crud

urlpatterns = [
    path('admin/', admin.site.urls),
    path('all/', fbv_crud,name='all'),
    path('all/<int:pk>/', fbv_crud,name='all'),
]
