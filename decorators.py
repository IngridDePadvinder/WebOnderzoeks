from django.shortcuts import redirect
from functools import wraps

from functools import wraps
from django.shortcuts import redirect

def groep_required(groep_naam):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if request.user.is_authenticated:
                if request.user.groups.filter(name=groep_naam).exists():
                    # Gebruiker is in de juiste groep 
                    return view_func(request, *args, **kwargs)
                else:
                    # Ingelogd maar niet in groep
                    return redirect('account')
            else:
                # Niet ingelogd
                return redirect('home')
        return wrapper
    return decorator


def not_logged_in(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('account')
        return view_func(request, *args, **kwargs)
    return wrapper