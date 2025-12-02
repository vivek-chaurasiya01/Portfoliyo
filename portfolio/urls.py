from django.contrib import admin
from django.urls import path
import portfolio.views as views   # 👈 yeh change important hai
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),

]
