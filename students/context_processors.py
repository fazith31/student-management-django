from pathlib import Path
from django.conf import settings


def static_version(request):
    """Return a version token derived from style.css mtime to prevent stale browser cache."""
    css_path = Path(settings.BASE_DIR) / 'students' / 'static' / 'css' / 'style.css'
    try:
        version = int(css_path.stat().st_mtime)
    except OSError:
        version = 1
    return {'css_version': version}

