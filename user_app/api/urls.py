from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .views import logout_view, registration_view
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView 
from rest_framework_simplejwt.views import TokenVerifyView
 


urlpatterns = [
    #this path for token authentication purpose 
    path("login/", obtain_auth_token, name="login"),

    ###########################################################33
    #this path for jwt authentication purpose
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    
    path("register/", registration_view, name="register"),
    path("logout/", logout_view, name="logout"),
]