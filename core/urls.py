from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from products.views import ProductViewSet
from accounts.views import RegisterView

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/', include(router.urls)),

    # Auth
    path('api/register/'      , RegisterView.as_view()        , name='auth_register'),
    path('api/login/'         , TokenObtainPairView.as_view() , name='token_obtain_pair'),
    path('api/token/refresh/' , TokenRefreshView.as_view()    , name='token_refresh'),
]
