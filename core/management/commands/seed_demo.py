"""Fill the site with fictional reviews and upcoming holidays: python manage.py seed_demo

Safe to run again: existing rows are left alone.
"""
from datetime import date, timedelta
from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils import timezone
from PIL import Image, ImageDraw, ImageFont

from models.holidays.models import Holiday
from models.reviews.models import Review

# company, representative, logo color, text
REVIEWS = [
    ('Sample Orchards', 'Jordan Example', '#2e7d32', 'Every container arrived on schedule this season, and dispatch always called before we had to ask.'),
    ('Demo Foods Co.', 'Taylor Sample', '#c62828', 'Clear communication from booking to delivery. The online tracking saved our team hours of phone calls.'),
    ('Placeholder Imports', 'Casey Demo', '#1565c0', 'A cutoff date moved at the last minute and they had already rescheduled our loads by the time I noticed.'),
    ('Example Furniture', 'Morgan Test', '#6a1b9a', 'Professional drivers, tidy paperwork and invoices that match the quote.'),
    ('Mock Paper Supply', 'Riley Example', '#ef6c00', 'We started with one trial shipment and now send them all of our port work.'),
    ('Fictional Farms', 'Avery Sample', '#00838f', 'Harvest season is hectic, but our export loads made it to the terminal on time.'),
]

NORMAL = 'Open Normal Hours 0600-1700'
# name, function giving its date in a year, office hours, terminal hours, rail hours
HOLIDAYS = [
    ("New Year's Day", lambda y: date(y, 1, 1), 'Closed', 'Closed', 'Closed'),
    ('Martin Luther King Jr. Day', lambda y: nth_weekday(y, 1, 0, 3), NORMAL, 'Open First Shift', 'Open 24 Hours'),
    ("Presidents' Day", lambda y: nth_weekday(y, 2, 0, 3), NORMAL, 'Open First Shift', 'Open 24 Hours'),
    ('Cesar Chavez Day', lambda y: date(y, 3, 31), NORMAL, 'TBD', 'Open 24 Hours'),
    ('Memorial Day', lambda y: nth_weekday(y, 6, 0, 1) - timedelta(days=7), 'Closed', 'Closed', 'Limited Hours'),
    ('Juneteenth', lambda y: date(y, 6, 19), NORMAL, 'Open First Shift', 'Open 24 Hours'),
    ('Independence Day', lambda y: date(y, 7, 4), 'Closed', 'Closed', 'Closed'),
    ('Labor Day', lambda y: nth_weekday(y, 9, 0, 1), 'Closed', 'Closed', 'Limited Hours'),
    ('Veterans Day', lambda y: date(y, 11, 11), NORMAL, 'Open First Shift', 'Open 24 Hours'),
    ('Thanksgiving Day', lambda y: nth_weekday(y, 11, 3, 4), 'Closed', 'Closed', 'Closed'),
    ('Christmas Day', lambda y: date(y, 12, 25), 'Closed', 'Closed', 'Closed'),
    ("New Year's Eve", lambda y: date(y, 12, 31), 'Open 0600-1200', 'Open First Shift', 'Limited Hours'),
]


def nth_weekday(year, month, weekday, n):
    """The nth weekday (Monday is 0) of a month."""
    first = date(year, month, 1)
    return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))


def logo(name, color):
    image = Image.new('RGB', (500, 300), color)
    ImageDraw.Draw(image).multiline_text(
        (250, 150), name.replace(' ', '\n', 1), fill='white', anchor='mm', align='center',
        font=ImageFont.load_default(56))
    buffer = BytesIO()
    image.save(buffer, 'PNG')
    return ContentFile(buffer.getvalue())


class Command(BaseCommand):
    help = 'Adds fictional reviews and upcoming holidays for demos.'

    def handle(self, *args, **options):
        reviews = holidays = 0
        for company, representative, color, text in REVIEWS:
            if Review.objects.filter(company=company).exists():
                continue
            review = Review(company=company, representative=representative, text=text)
            review.logo.save(f'{company.lower().replace(" ", "_").strip(".")}.png', logo(company, color))
            reviews += 1

        today = timezone.localdate()
        for name, date_in, office, terminal, rail in HOLIDAYS:
            day = date_in(today.year)
            if day <= today:  # the site only lists future dates
                day = date_in(today.year + 1)
            _, created = Holiday.objects.get_or_create(name=name, date=day, defaults={
                'acme_drayage_hours': office,
                **{f'{t}_hours': terminal for t in ('everport', 'matson', 'ssa', 'trapac')},
                **{f'{r}_hours': rail for r in ('bnsf', 'uprr')},
            })
            holidays += created
        self.stdout.write(f'Added {reviews} reviews and {holidays} holidays.')
