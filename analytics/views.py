from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
from datetime import date, timedelta
import json
from transactions.models import Transaction

@login_required
def dashboard(request):
    user = request.user
    today = date.today()
    month_start = today.replace(day=1)
    year_start  = today.replace(month=1, day=1)
    base_qs = Transaction.objects.filter(user=user)

    # Общая статистика
    totals = base_qs.aggregate(
        total_income=Sum('amount', filter=Q(type='income')),
        total_expense=Sum('amount', filter=Q(type='expense')),
    )
    total_income  = totals['total_income'] or 0
    total_expense = totals['total_expense'] or 0
    balance = total_income - total_expense

    # За месяц
    month_qs = base_qs.filter(date__gte=month_start)
    m = month_qs.aggregate(
        income=Sum('amount', filter=Q(type='income')),
        expense=Sum('amount', filter=Q(type='expense')),
    )
    month_income  = m['income'] or 0
    month_expense = m['expense'] or 0

    # Последние транзакции
    recent = base_qs.select_related('category').order_by('-date', '-created_at')[:10]

    # Pie: расходы по категориям (месяц)
    expense_by_cat = (
        base_qs.filter(type='expense', date__gte=month_start)
        .values('category__name', 'category__icon')
        .annotate(total=Sum('amount'))
        .order_by('-total')[:8]
    )
    pie_labels = [f"{i['category__icon'] or ''} {i['category__name'] or 'Без категории'}" for i in expense_by_cat]
    pie_data   = [float(i['total']) for i in expense_by_cat]

    # Bar: 6 месяцев
    MONTHS = ['Янв','Фев','Мар','Апр','Май','Июн','Июл','Авг','Сен','Окт','Ноя','Дек']
    bar_labels, bar_income, bar_expense = [], [], []
    for i in range(5, -1, -1):
        d = today.replace(day=1) - timedelta(days=i * 28)
        m_start = d.replace(day=1)
        m_end = d.replace(month=d.month % 12 + 1, day=1) if d.month < 12 else d.replace(year=d.year+1, month=1, day=1)
        mt = base_qs.filter(date__gte=m_start, date__lt=m_end).aggregate(
            inc=Sum('amount', filter=Q(type='income')),
            exp=Sum('amount', filter=Q(type='expense')),
        )
        bar_labels.append(f"{MONTHS[m_start.month-1]} {m_start.year}")
        bar_income.append(float(mt['inc'] or 0))
        bar_expense.append(float(mt['exp'] or 0))

    # Топ категорий расходов (год)
    top_cats = (
        base_qs.filter(type='expense', date__gte=year_start)
        .values('category__name', 'category__icon')
        .annotate(total=Sum('amount'), count=Count('id'))
        .order_by('-total')[:5]
    )

    return render(request, 'analytics/dashboard.html', {
        'balance': balance,
        'total_income': total_income, 'total_expense': total_expense,
        'month_income': month_income, 'month_expense': month_expense,
        'recent_transactions': recent,
        'top_expense_categories': top_cats,
        'chart_expense_labels': json.dumps(pie_labels, ensure_ascii=False),
        'chart_expense_data':   json.dumps(pie_data),
        'monthly_labels':       json.dumps(bar_labels, ensure_ascii=False),
        'monthly_income_data':  json.dumps(bar_income),
        'monthly_expense_data': json.dumps(bar_expense),
    })