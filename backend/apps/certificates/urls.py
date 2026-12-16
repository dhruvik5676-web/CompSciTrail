
from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.certificate_list,
        name='certificate_list'
    ),

    path(
        '<str:certificate_id>/',
        views.certificate_detail,
        name='certificate_detail'
    ),
]
