from core.views import *
from django.urls import path
from django.views.generic import TemplateView

app_name = 'core'

urlpatterns = [
    # path('', index, name='index'),
    path('index_main_check/', TemplateView.as_view(template_name='index_main_check.html'), name='index_main_check'),
    path('index_buyer/', TemplateView.as_view(template_name='index_buyer.html'), name='index_buyer'),
    path('index_seller/', TemplateView.as_view(template_name='index_seller.html'), name='index_seller'),
    path('index_check/', TemplateView.as_view(template_name='index_check.html'), name='index_check'),
    path('finish/', TemplateView.as_view(template_name='finish.html'), name='finish'),
    path('finish_seller/', TemplateView.as_view(template_name='finish_seller.html'), name='finish_seller'),
    path('forgot_password/', TemplateView.as_view(template_name='forgot_password.html'), name='forgot_password'),
    path('okay/', TemplateView.as_view(template_name='okay.html'), name='okay'),
    path('okay_buyer/', TemplateView.as_view(template_name='okay_buyer.html'), name='okay_buyer'),
    path('sign_in_buyer/', TemplateView.as_view(template_name='sign_in_buyer.html'), name='sign_in_buyer'),
    path('sign_in_seller/', TemplateView.as_view(template_name='sign_in_seller.html'), name='sign_in_seller'),
]