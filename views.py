from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Driver, Order
from .serializers import DriverSerializer, OrderSerializer
from .services import assign_driver
from django.contrib.auth.models import User

@api_view(['GET'])
def online_drivers(request):
    drivers = Driver.objects.filter(is_online=True, is_busy=False)
    serializer = DriverSerializer(drivers, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_order(request):
    client = User.objects.first()  # demo client
    order = Order.objects.create(client=client)
    driver = assign_driver(order)

    return Response({
        "order_id": order.id,
        "status": order.status,
        "driver": driver.id if driver else None
    })


@api_view(['POST'])
def complete_order(request, order_id):
    order = Order.objects.get(id=order_id)
    order.status = "COMPLETED"
    order.driver.is_busy = False
    order.driver.save()
    order.save()
    return Response({"message": "Order completed"})
