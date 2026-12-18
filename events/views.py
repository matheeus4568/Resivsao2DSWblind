from django.shortcuts import render
from django.views.generic import CreateView, UpdateView, ListView, DetailView, DeleteView
from .models import Event
from django.utils import timezone
from .forms import EventModelForm
from django.urls import reverse, reverse_lazy
from .mixins import TicketFormSetMixin, AuthorRequiredMixin
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class EventListView(ListView):
    model = Event
    template_name = 'events/index.html'
    context_object_name = 'events'
    
    def get_context_object_name(self, object_list):
        object_list = Event.objects.filter(date__gte=timezone.now().date()).order_by('date')
        return super().get_context_object_name(object_list)

class EventDetailView(DetailView):
    model = Event
    template_name = 'events/detail_event.html'
    context_object_name = 'event'

class EventCreateView(LoginRequiredMixin, TicketFormSetMixin, CreateView):
    model = Event
    form_class = EventModelForm
    template_name = 'events/form_event.html'
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse('events:detail', kwargs={'pk': self.object.id})
    

class EventUpdateView(AuthorRequiredMixin, TicketFormSetMixin, UpdateView):
    model = Event
    form_class = EventModelForm
    template_name = 'events/form_event.html'
    success_url = reverse_lazy('events:index')

class EventDeleteView(AuthorRequiredMixin, DeleteView):
    model = Event
    template_name = 'events/delete_event.html'
    success_url = reverse_lazy('events:index')