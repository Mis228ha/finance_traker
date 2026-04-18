from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Sum, Q
from datetime import date, timedelta
from .models import Transaction
from .forms import TransactionForm, TransactionFilterForm

def apply_filters(qs, form):
    if not form.is_valid():
        return qs
    type_    = form.cleaned_data.get('type')
    period   = form.cleaned_data.get('period')
    category = form.cleaned_data.get('category')
    date_from = form.cleaned_data.get('date_from')
    date_to   = form.cleaned_data.get('date_to')

    if type_:     qs = qs.filter(type=type_)
    if category:  qs = qs.filter(category=category)

    today = date.today()
    if period == 'today': qs = qs.filter(date=today)
    elif period == 'week':  qs = qs.filter(date__gte=today - timedelta(days=7))
    elif period == 'month': qs = qs.filter(date__year=today.year, date__month=today.month)
    elif period == 'year':  qs = qs.filter(date__year=today.year)

    if date_from: qs = qs.filter(date__gte=date_from)
    if date_to:   qs = qs.filter(date__lte=date_to)
    return qs

@login_required
def transaction_list(request):
    qs = Transaction.objects.filter(user=request.user).select_related('category')
    filter_form = TransactionFilterForm(request.GET or None, user=request.user)
    qs = apply_filters(qs, filter_form)

    totals = qs.aggregate(
        income=Sum('amount', filter=Q(type='income')),
        expense=Sum('amount', filter=Q(type='expense')),
    )
    income_total  = totals['income'] or 0
    expense_total = totals['expense'] or 0

    paginator = Paginator(qs, 15)
    page_obj  = paginator.get_page(request.GET.get('page'))

    return render(request, 'transactions/list.html', {
        'page_obj': page_obj, 'filter_form': filter_form,
        'income_total': income_total, 'expense_total': expense_total,
        'balance': income_total - expense_total,
    })

@login_required
def transaction_create(request):
    form = TransactionForm(request.POST or None, user=request.user)
    if request.method == 'POST' and form.is_valid():
        t = form.save(commit=False)
        t.user = request.user
        t.save()
        messages.success(request, '✅ Транзакция добавлена!')
        return redirect('transactions:list')
    return render(request, 'transactions/form.html', {'form': form, 'title': 'Новая транзакция'})

@login_required
def transaction_update(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    form = TransactionForm(request.POST or None, instance=transaction, user=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, '✅ Транзакция обновлена.')
        return redirect('transactions:list')
    return render(request, 'transactions/form.html', {'form': form, 'title': 'Редактировать', 'transaction': transaction})

@login_required
def transaction_delete(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk, user=request.user)
    if request.method == 'POST':
        transaction.delete()
        messages.success(request, '🗑️ Транзакция удалена.')
        return redirect('transactions:list')
    return render(request, 'transactions/confirm_delete.html', {'transaction': transaction})