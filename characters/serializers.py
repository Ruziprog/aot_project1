from rest_framework import serializers
from .models import Character

class CharacterSerializer(serializers.ModelSerializer):
    age = serializers.IntegerField(read_only=True)
    can_transform_into_titan = serializers.BooleanField(read_only=True)
    class Meta:
        model = Character
        fields = [
            'id', 'name', 'gender', 'birth_date', 'death_date', 'titan', 'age', 'description', 'can_transform_into_titan', 'image', 'nationality', 'division', 
            'created_at', 'updated_at', 'can_transform_into_titan'
]
        
class TitanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Character.titan.field.related_model
        fields = '__all__'

class DivisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Character.division.field.related_model
        fields = '__all__'