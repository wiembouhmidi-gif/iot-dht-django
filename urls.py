from rest_framework import routers
from .views import DHTDataViewSet

router = routers.DefaultRouter()
router.register(r'dht', DHTDataViewSet)

urlpatterns = router.urls
