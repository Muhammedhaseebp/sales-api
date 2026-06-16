"""
URL configuration for sales_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from sales.views import (ProductViewSet,SaleViewSet)
from accounts.views import RegisterView
from drf_spectacular.views import (SpectacularAPIView,SpectacularSwaggerView)
from sales.views import DashboardAPIView

router = DefaultRouter()
router.register('products',ProductViewSet)
router.register('sales',SaleViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("register/",RegisterView.as_view()),
    path("login/",obtain_auth_token),
    path("api/",include(router.urls)),
    path("schema/",SpectacularAPIView.as_view,name = "schema"),
    path("docs/",SpectacularSwaggerView.as_view(url_name= "schema"),name = "swagger_ui"),
    path("dashboard/",DashboardAPIView.as_view()) 
]
