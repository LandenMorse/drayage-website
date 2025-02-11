from django.core.mail import EmailMultiAlternatives
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views.generic import ListView

from django.conf import settings
from email_sending.forms import EmailForm
from models.reviews.models import Review





def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def services(request):
    return render(request, 'core/services.html')

def info(request):
    return render(request, 'core/info.html')

class review_list(ListView):
    model = Review
    template_name= 'core/reviews.html'
    context_object_name='reviews'
    paginate_by = 4

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        paginator = Paginator(self.get_queryset(), self.paginate_by)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        context['reviews'] = page_obj
        return context

def contact_us(request):
    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            email = form.cleaned_data.get('email')
            phone_number = form.cleaned_data.get('phone_number')
            message = form.cleaned_data.get('message')

            html_content = render_to_string('emails/contact.html', {
                'name': name,
                'email': email,
                'phone_number': phone_number,
                'message': message,
            })

            text_content = render_to_string('emails/contact.txt', {
                'name': name,
                'email': email,
                'phone_number': phone_number,
                'message': message,
            })

            email_message = EmailMultiAlternatives(
                subject=f"New Contact Form Submission: {name}",
                body = text_content,
                from_email=settings.EMAIL_HOST_USER,
                to=['sushishark00@outlook.com']
            )
            email_message.attach_alternative(html_content, 'text/html')
            email_message.send()

            return JsonResponse({"message" : "Success"}, status=200)
        return JsonResponse({"form": form.errors}, status=400)
    return render(request, 'core/contact.html', context={'form': EmailForm()})
def portal(request):
    return render(request, 'core/portal.html')