

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.public_site import views


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('courses/', include('apps.curriculum.urls')),

    path('accounts/', include('apps.accounts.urls')),
    path('manage/', include('apps.web_admin.urls')),
    path('assessments/', include('apps.assessments.urls')),
    path('certificates/', include('apps.certificates.urls')),
    
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
