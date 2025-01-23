from django.core.paginator import Paginator
from django.db.models.functions import Length
from django.shortcuts import render
from django.utils.timezone import now
from django.views.generic import ListView

from models.holidays.models import Holiday
from models.reviews.models import Review

def home(request):
    short_reviews = Review.objects.annotate(
        review_length = Length('text')
    ).filter(review_length__lte=30)

    return render(request, 'core/home.html', {'reviews':short_reviews})

def about(request):
    return render(request, 'core/about.html')

def services(request):
    return render(request, 'core/services.html')

class info(ListView):
    model = Holiday
    template_name='core/info.html'
    context_object_name='holidays'
    paginate_by = 5

    def get_queryset(self):
        today = now().date()
        return Holiday.objects.filter(date__gte=today).order_by('date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        paginator = Paginator(self.get_queryset(), self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        context['holidays'] = page_obj
        return context

class Reviews(ListView):
    model = Review
    template_name='core/reviews.html'
    context_object_name='reviews'
    paginate_by = 10

def portal(request):
    return render(request, 'core/portal.html')