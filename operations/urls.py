from rest_framework.routers import DefaultRouter
from .views import (
    TruckViewSet, DriverViewSet, CollectorViewSet,
    RouteViewSet, OfficialScheduleViewSet,
    ActualPickupViewSet, PickupCollectorViewSet,
    MaintenanceViewSet
)

router = DefaultRouter()

router.register('trucks', TruckViewSet)
router.register('drivers', DriverViewSet)
router.register('collectors', CollectorViewSet)
router.register('routes', RouteViewSet)
router.register('schedules', OfficialScheduleViewSet)
router.register('pickups', ActualPickupViewSet)
router.register('pickup-collectors', PickupCollectorViewSet)
router.register('maintenance', MaintenanceViewSet)

urlpatterns = router.urls
