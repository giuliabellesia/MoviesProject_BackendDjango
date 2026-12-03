from django.contrib import admin
from django.urls import path
from django.urls.conf import include
from drf_spectacular.views import (
    SpectacularAPIView, 
    SpectacularSwaggerView, 
    SpectacularRedocView
)
from .views import home
#niente ListMovies

urlpatterns = [
    path("", home, name="home"),
    path('admin/', admin.site.urls),
    path('api/v1/', include('movies.urls')),
    path('api/v1/auth/', include('rest_framework.urls')),
    path('api/dj-rest-auth/', include('dj_rest_auth.urls')),
    path('api/dj-rest-auth/registration', include('dj_rest_auth.registration.urls')),
    path('api/v1/schema/', SpectacularAPIView.as_view(), name="schema"),
    path('api/v1/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path('api/v1/schema/redoc/', SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    path('auth/', include('drf_social_oauth2.urls', namespace="drf")),
    path('social/', include('social_django.urls', namespace="social")),
]
