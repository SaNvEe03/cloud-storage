from . import views
from django.urls import include, path ,  reverse_lazy
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

# from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

# from rest_framework.routers import DefaultRouter
# from .views import MyModelViewSet

# router = DefaultRouter()
# router.register(r'mymodels', MyModelViewSet)


app_name = 'repoz'
urlpatterns = [ path('', views.index , name='home'),
               path('create_file/' , views.create_storage , name='create'),
               path('storage/<int:file_storage>/download/', views.storage, name='storage'),
                path('delete_file/<int:obj_id>/', views.delete_files, name='delete_file'),
            #    path('register/', views.register , name='register'),
            #    path('login/', auth_views.LoginView.as_view(template_name='register/login.html'), name='login'),
            #    path('logout/', views.logout_view , name= 'logout'),
            #    path('register/', views.register, name='register'),
               # path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
               # path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
               # path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
               # path('api/', include(router.urls)),
               
               
] 
