from django.contrib import admin
from django.urls import path, include
from reconcile.views import dashboard, signup, download_sample_orders, download_sample_courier

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", dashboard, name="dashboard"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("signup/", signup, name="signup"),
    path("sample-orders/", download_sample_orders, name="sample_orders"),
    path("sample-courier/", download_sample_courier, name="sample_courier"),
]
