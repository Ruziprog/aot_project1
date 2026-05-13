from django.contrib import admin
from .models import Character, CharacterRelationship, Titan, Division

@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ('name', 'gender', 'birth_date', 'death_date', 'titan', 'nationality', 'division')
    search_fields = ('name', 'description')
    list_filter = ('gender', 'nationality', 'division')

@admin.register(Titan)
class TitanAdmin(admin.ModelAdmin):
    list_display = ('name', 'height', 'weight')
    search_fields = ('name', 'description')
    list_filter = ('height', 'weight')

@admin.register(Division)
class DivisionAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name', 'description')
    list_filter = ('name',)

@admin.register(CharacterRelationship)
class CharacterRelationshipAdmin(admin.ModelAdmin):
    list_display = ['character_from', 'character_to', 'relation_type']
    list_filter = ['relation_type']
    search_fields = ['character_from__name', 'character_to__name']
    fields = ['character_from', 'character_to', 'relation_type', 'description']
