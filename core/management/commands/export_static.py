"""Save the site as plain files for static hosting such as GitHub Pages.

    python manage.py export_static _site --host example.github.io --base /repo-name
"""
import re
import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.test import Client
from django.utils import timezone

PAGES = ['/', '/about/', '/services/', '/info/', '/portal/', '/reviews/', '/contact/']
HOLIDAY_API = '/api/holidays/?month=${month}&year=${year}'
MONTHS = 24
NOTICE = ('<p class="bg-warning text-dark text-center small m-0 py-1">Portfolio demo. '
          'The company, reviews and holiday hours shown here are fictional.</p>')


class Command(BaseCommand):
    help = 'Exports the site as static files.'

    def add_arguments(self, parser):
        parser.add_argument('output', type=Path)
        parser.add_argument('--host', default='localhost')
        parser.add_argument('--base', default='', help='Path the site is served under, e.g. /repo-name')

    def handle(self, *args, output, host, base, **options):
        if output.exists():
            raise CommandError(f'{output} already exists.')
        self.output, self.base = output, base.rstrip('/')
        settings.ALLOWED_HOSTS = [host]
        self.client = Client(SERVER_NAME=host)

        for path in PAGES:
            self.save_page(path, path)
        page = 2
        while f'?page={page}"' in self.get('/reviews/', page=page - 1).content.decode():
            self.save_page(f'/reviews/page/{page}/', '/reviews/', page=page)
            page += 1

        # Admin assets aren't needed: there is no admin on a static site.
        shutil.copytree(settings.BASE_DIR / 'static', output / 'static', ignore=shutil.ignore_patterns('admin'))
        if Path(settings.MEDIA_ROOT).exists():
            shutil.copytree(settings.MEDIA_ROOT, output / 'media')
        self.save_holidays()
        self.stdout.write(f'Exported to {output}')

    def get(self, path, **query):
        response = self.client.get(path, query, secure=True)
        if response.status_code != 200:
            raise CommandError(f'{path} returned {response.status_code}')
        return response

    def write(self, path, content):
        file = self.output / path.lstrip('/')
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding='utf-8', newline='\n')

    def save_page(self, target, source, **query):
        html = self.get(source, **query).content.decode()
        html = re.sub(r'href="\?page=(\d+)"',
                      lambda m: 'href="/reviews/"' if m[1] == '1' else f'href="/reviews/page/{m[1]}/"', html)
        # Root-relative links in attributes, CSS url() and JSON-LD values.
        html = re.sub(r'''(=["']|url\(["']?|": ")/(?!/)''', rf'\g<1>{self.base}/', html)
        html = re.sub(r'(<body[^>]*>)', rf'\1{NOTICE}', html, count=1)
        self.write(f'{target}index.html', html)

    def save_holidays(self):
        """Replace the holidays API with one JSON file per month."""
        today = timezone.localdate()
        for i in range(MONTHS):
            years, month = divmod(today.month - 1 + i, 12)
            year, month = today.year + years, month + 1
            self.write(f'/api/holidays/{year}-{month}.json',
                       self.get('/api/holidays/', year=year, month=month).content.decode())
        script = self.output / 'static/js/holidays.js'
        source = script.read_text(encoding='utf-8')
        if HOLIDAY_API not in source:
            raise CommandError('holidays.js no longer calls the API as expected; update HOLIDAY_API.')
        script.write_text(source.replace(HOLIDAY_API, self.base + '/api/holidays/${year}-${month}.json'),
                          encoding='utf-8', newline='\n')
