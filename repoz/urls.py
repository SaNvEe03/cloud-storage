from . import views
from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
app_name = 'repoz'
urlpatterns = [ path('', views.index , name='home'),
               path('create_file/' , views.create_storage , name='create'),
               path('storage/<int:file_storage>/download/', views.storage, name='storage'),
               path('register/', views.register , name='register'),
               path('login/', auth_views.LoginView.as_view(template_name='register/login.html'), name='login'),
            #    path('logout/', views.logout_view , name= 'logout'),
               path('register/', views.register, name='register'),
]

# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)