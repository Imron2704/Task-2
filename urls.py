from django.urls import path
from .views import online_drivers, create_order, complete_order

urlpatterns = [
    path('drivers/online/', online_drivers),
    path('orders/', create_order),
    path('orders/<int:order_id>/complete/', complete_order),
]
