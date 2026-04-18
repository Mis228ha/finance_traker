from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(pattern_name='analytics:dashboard'), name='home'),
    path('users/', include('users.urls', namespace='users')),
    path('transactions/', include('transactions.urls', namespace='transactions')),
    path('categories/', include('categories.urls', namespace='categories')),
    path('analytics/', include('analytics.urls', namespace='analytics')),
]