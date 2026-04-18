from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    INCOME = 'income'
    EXPENSE = 'expense'
    TYPE_CHOICES = [(INCOME, 'Доход'), (EXPENSE, 'Расход')]
    ICON_CHOICES = [
        ('💰', 'Деньги'), ('🍕', 'Еда'), ('🚗', 'Транспорт'),
        ('🏠', 'Жильё'), ('💊', 'Здоровье'), ('🎓', 'Образование'),
        ('🎮', 'Развлечения'), ('👗', 'Одежда'), ('✈️', 'Путешествия'),
        ('💼', 'Работа'), ('📱', 'Техника'), ('🎁', 'Подарки'), ('💸', 'Другое'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=100, verbose_name='Название')
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, verbose_name='Тип')
    icon = models.CharField(max_length=10, choices=ICON_CHOICES, default='💸', verbose_name='Иконка')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']
        unique_together = ['user', 'name', 'type']

    def __str__(self):
        return f"{self.icon} {self.name}"