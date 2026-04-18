from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    CURRENCY_CHOICES = [
        ('RUB', '₽ Рубль'),
        ('USD', '$ Доллар'),
        ('EUR', '€ Евро'),
        ('KZT', '₸ Тенге'),
        ('GBP', '£ Фунт'),
    ]

    CURRENCY_SYMBOLS = {
        'RUB': '₽',
        'USD': '$',
        'EUR': '€',
        'KZT': '₸',
        'GBP': '£',
    }

    user            = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    currency        = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='RUB')
    auto_reset      = models.BooleanField(default=True, verbose_name='Авто-очистка 1-го числа')
    last_reset_date = models.DateField(null=True, blank=True, verbose_name='Дата последней очистки')

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'

    def __str__(self):
        return f"Профиль {self.user.username}"

    @property
    def currency_symbol(self):
        symbols = {'RUB': '₽', 'USD': '$', 'EUR': '€', 'KZT': '₸', 'GBP': '£'}
        return symbols.get(self.currency, '₽')


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()