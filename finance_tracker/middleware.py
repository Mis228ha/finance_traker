from datetime import date
from transactions.models import Transaction


class AutoResetMiddleware:
    """
    Проверяет при каждом запросе: если наступил новый месяц
    и у пользователя включена авто-очистка — удаляет транзакции.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            try:
                profile = request.user.profile
                today   = date.today()
                first_of_month = today.replace(day=1)

                if (
                    profile.auto_reset and
                    (profile.last_reset_date is None or
                     profile.last_reset_date < first_of_month)
                ):
                    Transaction.objects.filter(user=request.user).delete()
                    profile.last_reset_date = first_of_month
                    profile.save(update_fields=['last_reset_date'])

            except Exception:
                pass

        return self.get_response(request)