from django.urls import path
from .views import HomePageView, AboutPageView , CustomerListView, CustomerDetailView, CustomerCreateView, CustomerUpdateView, CustomerDeleteView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('blog/', CustomerListView.as_view(), name='customer'),
    path('blog/<int:pk>', CustomerDetailView.as_view(), name='customer_detail'),
    path('blog/create', CustomerCreateView.as_view(), name='customer_create'),
    path('blog/<int:pk>/edit', CustomerUpdateView.as_view(), name='customer_update'),
    path('blog/<int:pk>/delete', CustomerDeleteView.as_view(), name='customer_delete'),
]