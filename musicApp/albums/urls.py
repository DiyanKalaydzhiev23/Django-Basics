from django.urls import path, include
from albums import views

app_name = 'albums'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('albums/', include([
        path('create/', views.AlbumCreateView.as_view(), name='create'),
        path('<int:pk>/', include([
            path('', views.AlbumDetailView.as_view(), name='detail'),
            path('edit/', views.AlbumEditView.as_view(), name='edit'),
            path('delete/', views.AlbumDeleteView.as_view(), name='delete'),
        ])),
    ])),
]