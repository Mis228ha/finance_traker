from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register/',        views.RegisterView.as_view(), name='register'),
    path('login/',           views.login_view,             name='login'),
    path('logout/',          views.logout_view,            name='logout'),
    path('currency/',        views.change_currency,        name='change_currency'),
    path('auto-reset/',      views.toggle_auto_reset,      name='toggle_auto_reset'),
    path('clear/',           views.clear_transactions,     name='clear_transactions'),
]