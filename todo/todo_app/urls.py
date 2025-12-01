from django.urls import path
from todo_app import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', views.home, name='home'),
    path('delete/<int:id>/', views.delete_task, name='delete'),
    path('edit/<int:id>/', views.edit_task, name="edit"),  
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)