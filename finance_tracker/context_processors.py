def user_profile(request):
    if request.user.is_authenticated:
        try:
            from users.models import UserProfile
            profile, _ = UserProfile.objects.get_or_create(user=request.user)
            return {
                'currency_symbol': profile.currency_symbol,
                'currency_code':   profile.currency,
                'auto_reset':      profile.auto_reset,
            }
        except Exception:
            pass
    return {
        'currency_symbol': '₽',
        'currency_code':   'RUB',
        'auto_reset':      True,
    }