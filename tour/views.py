from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from .models import Tour 
from .forms import TourForm

# Create your views here.

class TourList(ListView):
    model = Tour
    template_name = 'tour_list.html'
    context_object_name = 'tours'
    
class TourCreate(CreateView):
    model = Tour
    form_class = TourForm
    template_name = 'tour_form.html'
    success_url = reverse_lazy('tour:tour_list')
    

class TourDetail(DetailView):
    model = Tour
    template_name = 'tour_detail.html'
    context_object_name = 'tour'
    

class TourUpdate(UpdateView):
    model = Tour
    form_class = TourForm
    template_name = 'tour_form.html'
    success_url= reverse_lazy('tour:tour_list')
    
    
class TourDelete(DeleteView):
    model = Tour
    template_name = 'tour_delete.html'
    context_object_name = 'tour'
    success_url = reverse_lazy('tour:tour_list')
    