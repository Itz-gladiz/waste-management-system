from django.contrib import admin
from .models import (
    Truck, Driver, Collector, Route,
    OfficialSchedule, ActualPickup,
    PickupCollector, Maintenance
)
# Register your models here.


admin.site.register(Truck)
admin.site.register(Driver)
admin.site.register(Collector)
admin.site.register(Route)
admin.site.register(OfficialSchedule)
admin.site.register(ActualPickup)
admin.site.register(PickupCollector)
admin.site.register(Maintenance)
