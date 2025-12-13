from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView, UpdateView, CreateView, DeleteView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Customer
from django.urls import reverse_lazy

class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

class CustomerListView(ListView):
    model = Customer
    context_object_name = 'customers'
    template_name = 'app/customer_list.html'

class CustomerDetailView(DetailView):
    model = Customer
    context_object_name = 'customer'
    template_name = 'app/customer_detail.html'

class CustomerCreateView(CreateView):
    model = Customer
    fields = ['user', 'body' , 'first_name', 'last_name', 'email' , 'password_hash' , 'phone_number' , 'shipping_address' , 'billing_address']
    template_name = 'app/customer_form.html'
    template_name = 'app/customer_create.html'

class CustomerUpdateView(UpdateView):
    model = Customer
    fields = ['user', 'body' , 'first_name', 'last_name', 'email' , 'password_hash' , 'phone_number' , 'shipping_address' , 'billing_address']
    template_name = 'app/customer_update.html'

class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = 'app/customer_delete.html'
    success_url = reverse_lazy('customer')