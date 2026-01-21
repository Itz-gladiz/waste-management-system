from rest_framework import serializers
from .models import (
    Truck, Driver, Collector, Route,
    OfficialSchedule, ActualPickup,
    PickupCollector, Maintenance
)

class TruckSerializer(serializers.ModelSerializer):
    class Meta:
        model = Truck
        fields = '__all__'


class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = '__all__'


class CollectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Collector
        fields = '__all__'


class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = '__all__'


class OfficialScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = OfficialSchedule
        fields = '__all__'


class ActualPickupSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActualPickup
        fields = '__all__'


class PickupCollectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = PickupCollector
        fields = '__all__'


class MaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maintenance
        fields = '__all__'
