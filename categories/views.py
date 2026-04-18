from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category
from .forms import CategoryForm

@login_required
def category_list(request):
    return render(request, 'categories/list.html', {
        'income_cats':  Category.objects.filter(user=request.user, type='income'),
        'expense_cats': Category.objects.filter(user=request.user, type='expense'),
    })

@login_required
def category_create(request):
    form = CategoryForm(request.POST or None, user=request.user)
    if request.method == 'POST' and form.is_valid():
        category = form.save(commit=False)
        category.user = request.user
        category.save()
        messages.success(request, f'Категория «{category.name}» создана.')
        return redirect('categories:list')
    return render(request, 'categories/form.html', {'form': form, 'title': 'Новая категория'})

@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    form = CategoryForm(request.POST or None, instance=category, user=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Категория «{category.name}» обновлена.')
        return redirect('categories:list')
    return render(request, 'categories/form.html', {'form': form, 'title': 'Редактировать'})

@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    if request.method == 'POST':
        name = category.name
        category.delete()
        messages.success(request, f'Категория «{name}» удалена.')
        return redirect('categories:list')
    return render(request, 'categories/confirm_delete.html', {'category': category})