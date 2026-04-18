from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import RegisterForm, LoginForm
from .models import UserProfile
from categories.models import Category
from transactions.models import Transaction


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('analytics:dashboard')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('analytics:dashboard')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save()
        defaults = [
            {'name': 'Зарплата',    'type': 'income',  'icon': '💼'},
            {'name': 'Фриланс',     'type': 'income',  'icon': '💰'},
            {'name': 'Подарки',     'type': 'income',  'icon': '🎁'},
            {'name': 'Еда',         'type': 'expense', 'icon': '🍕'},
            {'name': 'Транспорт',   'type': 'expense', 'icon': '🚗'},
            {'name': 'Жильё',       'type': 'expense', 'icon': '🏠'},
            {'name': 'Здоровье',    'type': 'expense', 'icon': '💊'},
            {'name': 'Развлечения', 'type': 'expense', 'icon': '🎮'},
            {'name': 'Одежда',      'type': 'expense', 'icon': '👗'},
        ]
        for cat in defaults:
            Category.objects.create(user=user, **cat)
        login(self.request, user)
        messages.success(self.request, f'Добро пожаловать, {user.username}!')
        return redirect(self.success_url)


def login_view(request):
    if request.user.is_authenticated:
        return redirect('analytics:dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, f'С возвращением, {form.get_user().username}!')
        return redirect(request.GET.get('next', 'analytics:dashboard'))
    elif request.method == 'POST':
        messages.error(request, 'Неверное имя пользователя или пароль.')
    return render(request, 'users/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'Вы вышли из системы.')
    return redirect('users:login')


def get_or_create_profile(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile


@login_required
def change_currency(request):
    if request.method == 'POST':
        currency = request.POST.get('currency', 'RUB')
        if currency in ['RUB', 'USD', 'EUR', 'KZT', 'GBP']:
            profile = get_or_create_profile(request.user)
            profile.currency = currency
            profile.save(update_fields=['currency'])
            messages.success(request, f'Валюта изменена на {currency}.')
    return redirect(request.META.get('HTTP_REFERER', 'analytics:dashboard'))


@login_required
def toggle_auto_reset(request):
    if request.method == 'POST':
        profile = get_or_create_profile(request.user)
        profile.auto_reset = not profile.auto_reset
        profile.save(update_fields=['auto_reset'])
        status = 'включена' if profile.auto_reset else 'выключена'
        messages.success(request, f'Авто-очистка {status}.')
    return redirect(request.META.get('HTTP_REFERER', 'analytics:dashboard'))


@login_required
def clear_transactions(request):
    if request.method == 'POST':
        type_ = request.POST.get('type', 'all')
        if type_ == 'income':
            Transaction.objects.filter(user=request.user, type='income').delete()
            messages.success(request, '✅ Все доходы удалены.')
        elif type_ == 'expense':
            Transaction.objects.filter(user=request.user, type='expense').delete()
            messages.success(request, '✅ Все расходы удалены.')
        else:
            Transaction.objects.filter(user=request.user).delete()
            messages.success(request, '✅ Все транзакции удалены.')
    return redirect('transactions:list')