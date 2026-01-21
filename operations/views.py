from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import (
    Truck, Driver, Collector, Route,
    OfficialSchedule, ActualPickup,
    PickupCollector, Maintenance
)
from .serializers import (
    TruckSerializer, DriverSerializer, CollectorSerializer,
    RouteSerializer, OfficialScheduleSerializer,
    ActualPickupSerializer, PickupCollectorSerializer,
    MaintenanceSerializer
)
# Create your views here.
class TruckViewSet(ModelViewSet):
    queryset = Truck.objects.all()
    serializer_class = TruckSerializer


class DriverViewSet(ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer


class CollectorViewSet(ModelViewSet):
    queryset = Collector.objects.all()
    serializer_class = CollectorSerializer


class RouteViewSet(ModelViewSet):
    queryset = Route.objects.all()
    serializer_class = RouteSerializer


class OfficialScheduleViewSet(ModelViewSet):
    queryset = OfficialSchedule.objects.all()
    serializer_class = OfficialScheduleSerializer


class ActualPickupViewSet(ModelViewSet):
    queryset = ActualPickup.objects.all()
    serializer_class = ActualPickupSerializer


class PickupCollectorViewSet(ModelViewSet):
    queryset = PickupCollector.objects.all()
    serializer_class = PickupCollectorSerializer


class MaintenanceViewSet(ModelViewSet):
    queryset = Maintenance.objects.all()
    serializer_class = MaintenanceSerializer
