from django.db import transaction
from .models import Driver

@transaction.atomic
def assign_driver(order):
    driver = (
        Driver.objects
        .select_for_update()
        .filter(is_online=True, is_busy=False)
        .first()
    )

    if not driver:
        return None

    driver.is_busy = True
    driver.save()

    order.driver = driver
    order.status = "ASSIGNED"
    order.save()

    return driver
