"""
WSGI config for myproject project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os
from pathlib import Path

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

application = get_wsgi_application()
app = application

if os.environ.get('VERCEL') and not os.environ.get('DATABASE_URL'):
    tmp_db = Path('/tmp/db.sqlite3')
    if not tmp_db.exists():
        from django.core.management import call_command

        call_command('migrate', interactive=False, verbosity=0)
