
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('movie/', include('watchlist_app.api.urls')),  # Include watchlist_app URLs
    path('api-auth/', include('rest_framework.urls')),  # Include DRF authentication URLs
    path('account/', include('user_app.api.urls')),  # Include user_app URLs
    
]
