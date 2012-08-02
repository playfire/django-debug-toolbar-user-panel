from django.conf import settings

__all__ = []

_DEFAULTS = {
    'DEBUG_TOOLBAR_USER_DEBUG': False,
    }

for key, value in _DEFAULTS.iteritems():
    try:
        getattr(settings, key)
    except AttributeError:
        setattr(settings, key, value)
    # Suppress errors from DJANGO_SETTINGS_MODULE not being set
    except ImportError:
        pass