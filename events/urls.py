from django.urls import path, include
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.EventListView.as_view(), name='index'),
    path('<int:pk>', views.EventDetailView.as_view(), name='detail'),
    path('new/', views.EventCreateView.as_view(), name='create'),
    path('<int:pk>/edit', views.EventUpdateView.as_view(), name='update'),
    path('<int:pk>/delete', views.EventDeleteView.as_view(), name='delete'),
]