from django.db import models

# Create your models here.
from django.db import models

class Truck(models.Model):
    truck_id = models.AutoField(primary_key=True)
    plate_number = models.CharField(max_length=20, unique=True)
    capacity = models.IntegerField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.plate_number

class Driver(models.Model):
    driver_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Collector(models.Model):
    collector_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Route(models.Model):
    route_id = models.AutoField(primary_key=True)
    zone = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.zone


# 5. OFFICIAL SCHEDULE
class OfficialSchedule(models.Model):
    schedule_id = models.AutoField(primary_key=True)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    pickup_day = models.CharField(max_length=20)
    pickup_time = models.TimeField()

    def __str__(self):
        return f"{self.route.zone} - {self.pickup_day}"


# 6. ACTUAL PICKUP
class ActualPickup(models.Model):
    pickup_id = models.AutoField(primary_key=True)
    schedule = models.ForeignKey(OfficialSchedule, on_delete=models.CASCADE)
    truck = models.ForeignKey(Truck, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    pickup_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('COMPLETED', 'Completed'),
            ('MISSED', 'Missed'),
            ('DELAYED', 'Delayed'),
        ]
    )

    def __str__(self):
        return f"Pickup {self.pickup_id} - {self.status}"


# 7. PICKUP_COLLECTORS (Junction Table)
class PickupCollector(models.Model):
    pickup = models.ForeignKey(ActualPickup, on_delete=models.CASCADE)
    collector = models.ForeignKey(Collector, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('pickup', 'collector')


# 8. MAINTENANCE
class Maintenance(models.Model):
    maintenance_id = models.AutoField(primary_key=True)
    truck = models.ForeignKey(Truck, on_delete=models.CASCADE)
    issue_description = models.TextField()
    maintenance_date = models.DateField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.truck.plate_number} - {self.maintenance_date}"

