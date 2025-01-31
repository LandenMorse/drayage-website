from django.core.paginator import Paginator
from django.db.models.functions import Length
from django.shortcuts import render
from django.utils.timezone import now
from django.views.generic import ListView

from models.holidays.models import Holiday
from models.reviews.models import Review, get_reviews_under_length


def home(request):
    return render(request, 'core/home.html' )

def about(request):
    return render(request, 'core/about.html')

def services(request):
    return render(request, 'core/services.html')

class info_list(ListView):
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

class review_list(ListView):
    model = Review
    template_name='core/reviews.html'
    context_object_name='reviews'
    paginate_by = 4

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        paginator = Paginator(self.get_queryset(), self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        context['reviews'] = page_obj
        return context

def portal(request):
    return render(request, 'core/portal.html')