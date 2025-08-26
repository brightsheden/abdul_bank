
from django.contrib import admin
from django.urls import path,include
from ninja import NinjaAPI

from ninja.security import HttpBearer
from rest_framework_simplejwt.authentication import JWTAuthentication as DRFJWTAuth

from base.api import router as base_api

class JWTAuth(HttpBearer):
    def authenticate(self, request, token):
        drf_auth = DRFJWTAuth()
        validated = drf_auth.authenticate(request)
        if validated is not None:
            user, _ = validated
            return user
        

api = NinjaAPI(
    title="My first app",
    auth = JWTAuth(),
    openapi_extra={
        "info": {"termsOfService": "firstapp.org"}
    },
    description="my app Docs",
)



        
api.add_router("/base/", base_api)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', api.urls)
]
