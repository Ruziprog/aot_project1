from datetime import date

from django.db import models

class Character(models.Model):
    class Gender(models.TextChoices):
        MALE = 'M', 'Male'
        FEMALE = 'F', 'Female'
    name = models.CharField(max_length=100, unique=True)
    gender = models.CharField(max_length=1, choices=Gender.choices)
    birth_date = models.DateField(null=True, blank=True)
    death_date = models.DateField(null=True, blank=True)
    titan = models.ForeignKey(
        'Titan', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='shifters',
        help_text="Если персонаж может превращаться в титана"
    )
    @property
    def age(self):
        if self.birth_date:
            end_date = self.death_date if self.death_date else date.today()
            return end_date.year - self.birth_date.year
        return None
    description = models.TextField()
    @property
    def can_transform_into_titan(self):
        return self.titan is not None
    image = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Nationality(models.TextChoices):
        ELDIA = 'E', 'Eldia'
        MARLEY = 'M', 'Marley'
        OTHER = 'O', 'Other'
    nationality = models.CharField(max_length=1, choices=Nationality.choices)
    division = models.ForeignKey(
        'Division',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='members',
        help_text="Если персонаж является членом одной из военных дивизий"
    )

    class Meta:
        verbose_name = 'Character'
        verbose_name_plural = 'Characters'
        ordering = ['name']

    def __str__(self):
        return self.name
    

class Titan(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    height = models.FloatField(help_text='Height in meters')
    weight = models.FloatField(help_text='Weight in kilograms')
    can_transform_into_human = models.BooleanField(default=False)
    class TitanType(models.TextChoices):
        COLOSSAL = 'colossal', 'Colossal'
        ARMOR = 'armor', 'Armored'
        FEMALE = 'female', 'Female'
        BEAST = 'beast', 'Beast'
        JAW = 'jaw', 'Jaw'
        CART = 'cart', 'Cart'
        WAR_HAMMER = 'war_hammer', 'War Hammer'
        ATTACK = 'attack', 'Attack'
        FOUNDING = 'founding', 'Founding'
        PURE_TITAN = 'pure', 'Pure Titan'
    titan_type = models.CharField(max_length=10, choices=TitanType.choices)
    image = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

    class Meta:
        verbose_name = 'Titan'
        verbose_name_plural = 'Titans'
        ordering = ['name']

    def __str__(self):
        return self.name
    
class Division(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    class DivisionType(models.TextChoices):
        SURVEY_CORPS = 'S', 'Survey Corps'
        GARRISON = 'G', 'Garrison'
        MILITARY_POLICE = 'M', 'Military Police'
    division_type = models.CharField(max_length=1, choices=DivisionType.choices)
    symbol = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Division'
        verbose_name_plural = 'Divisions'
        ordering = ['name']

    def __str__(self):
        return self.name
    

# characters/models.py
class CharacterRelationship(models.Model):
    RELATION_TYPES = [
        ('friend', 'Друг'),
        ('enemy', 'Враг'),
        ('family', 'Семья'),
        ('superior', 'Командир'),
        ('subordinate', 'Подчиненный'),
    ]
    
    character_from = models.ForeignKey(Character, on_delete=models.CASCADE, related_name='relations_from')
    character_to = models.ForeignKey(Character, on_delete=models.CASCADE, related_name='relations_to')
    relation_type = models.CharField(max_length=20, choices=RELATION_TYPES)
    description = models.TextField(blank=True)