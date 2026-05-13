# characters/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from django.views.generic import RedirectView

router = DefaultRouter()
router.register(r'api/characters', views.CharacterViewSet)
router.register(r'api/titans', views.TitanViewSet)
router.register(r'api/divisions', views.DivisionViewSet)

urlpatterns = [
    path('', views.index, name='index'),
    path('characters/', views.character_list, name='character_list'),
    path('characters/<int:pk>/', views.character_detail, name='character_detail'),
    path('titans/', views.titan_list, name='titan_list'),
    path('titans/<int:pk>/', views.titan_detail, name='titan_detail'),
    path('divisions/', views.division_list, name='division_list'),
    path('divisions/<int:pk>/', views.division_detail, name='division_detail'),
    path('api/', views.api_documentation, name='api_documentation'),
    path('api/', RedirectView.as_view(url='/api/characters/', permanent=False), name='api_redirect'),

    path('', include(router.urls)),
]