from django import forms
from .models import Transaction
from categories.models import Category

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['type', 'amount', 'category', 'date', 'description']
        widgets = {
            'type':        forms.Select(attrs={'class': 'form-select'}),
            'amount':      forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
            'category':    forms.Select(attrs={'class': 'form-select'}),
            'date':        forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Описание'}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if self.user:
            self.fields['category'].queryset = Category.objects.filter(user=self.user)
        self.fields['category'].empty_label = '— Без категории —'

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        type_ = cleaned_data.get('type')
        if category and type_ and category.type != type_:
            raise forms.ValidationError(
                f'Категория «{category.name}» не подходит для выбранного типа операции.'
            )
        return cleaned_data

class TransactionFilterForm(forms.Form):
    TYPE_CHOICES = [('', 'Все'), ('income', 'Доходы'), ('expense', 'Расходы')]
    PERIOD_CHOICES = [
        ('', 'Весь период'), ('today', 'Сегодня'), ('week', 'Неделя'),
        ('month', 'Месяц'), ('year', 'Год'),
    ]
    type     = forms.ChoiceField(choices=TYPE_CHOICES, required=False,
                                 widget=forms.Select(attrs={'class': 'form-select form-select-sm'}))
    period   = forms.ChoiceField(choices=PERIOD_CHOICES, required=False,
                                 widget=forms.Select(attrs={'class': 'form-select form-select-sm'}))
    category = forms.ModelChoiceField(queryset=Category.objects.none(), required=False,
                                      empty_label='Все категории',
                                      widget=forms.Select(attrs={'class': 'form-select form-select-sm'}))
    date_from = forms.DateField(required=False,
                                widget=forms.DateInput(attrs={'class': 'form-control form-control-sm', 'type': 'date'}))
    date_to   = forms.DateField(required=False,
                                widget=forms.DateInput(attrs={'class': 'form-control form-control-sm', 'type': 'date'}))

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['category'].queryset = Category.objects.filter(user=user)