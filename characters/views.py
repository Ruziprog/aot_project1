from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Character, Titan, Division
from .serializers import CharacterSerializer, TitanSerializer, DivisionSerializer
from django.db.models import Q


def index(request):
    """Главная страница"""
    total_characters = Character.objects.count()
    total_titans = Titan.objects.count()
    total_shifters = Character.objects.filter(titan__isnull=False).count()
    total_divisions = Division.objects.count()
    featured_characters = Character.objects.select_related('titan', 'division').all()[:4]
    nine_titans = Titan.objects.exclude(titan_type='pure_titan')[:9]
    
    context = {
        'total_characters': total_characters,
        'total_titans': total_titans,
        'total_shifters': total_shifters,
        'total_divisions': total_divisions,
        'featured_characters': featured_characters,
        'nine_titans': nine_titans,
    }
    return render(request, 'index.html', context)


def character_list(request):
    """Список всех персонажей с фильтрацией"""
    characters = Character.objects.select_related('titan', 'division').all()
    
    # Поиск по имени
    search_query = request.GET.get('search', '')
    if search_query:
        characters = characters.filter(name__icontains=search_query)
    
    # Фильтр по полу
    gender_filter = request.GET.get('gender', '')
    if gender_filter:
        characters = characters.filter(gender=gender_filter)
    
    # Фильтр по национальности
    nationality_filter = request.GET.get('nationality', '')
    if nationality_filter:
        characters = characters.filter(nationality=nationality_filter)
    
    # Фильтр по статусу титана
    titan_filter = request.GET.get('titan_status', '')
    if titan_filter == 'shifter':
        characters = characters.filter(titan__isnull=False)
    elif titan_filter == 'human':
        characters = characters.filter(titan__isnull=True)
    
    context = {
        'characters': characters,
        'search_query': search_query,
        'gender_filter': gender_filter,
        'nationality_filter': nationality_filter,
        'titan_filter': titan_filter,
    }
    return render(request, 'characters/character_list.html', context)


def character_detail(request, pk):
    """Детальная страница персонажа"""
    character = get_object_or_404(
        Character.objects.select_related('titan', 'division'), 
        pk=pk
    )
    return render(request, 'characters/character_detail.html', {'character': character})


def titan_list(request):
    """Список всех титанов"""
    titans = Titan.objects.all()
    return render(request, 'titans/titan_list.html', {'titans': titans})


def titan_detail(request, pk):
    """Детальная страница титана"""
    titan = get_object_or_404(Titan, pk=pk)
    shifters = Character.objects.filter(titan=titan)
    return render(request, 'titans/titan_detail.html', {'titan': titan, 'shifters': shifters})


def division_list(request):
    """Список всех подразделений"""
    divisions = Division.objects.all()
    return render(request, 'factions/division_list.html', {'divisions': divisions})


def division_detail(request, pk):
    """Детальная страница подразделения"""
    division = get_object_or_404(Division, pk=pk)
    members = Character.objects.filter(division=division)
    return render(request, 'factions/division_detail.html', {'division': division, 'members': members})

# characters/views.py
def api_documentation(request):
    """Страница документации API"""
    return render(request, 'api_documentation.html')

class CharacterViewSet(viewsets.ModelViewSet):
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['gender', 'nationality', 'division']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'birth_date', 'death_date']

class TitanViewSet(viewsets.ModelViewSet):
    queryset = Titan.objects.all()
    serializer_class = TitanSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'height', 'weight']

class DivisionViewSet(viewsets.ModelViewSet):
    queryset = Division.objects.all()
    serializer_class = DivisionSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name']