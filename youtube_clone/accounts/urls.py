from django.urls import path
from .views import LoginView

urlpatterns = [
    path('', LoginView.as_view(), name='user_login'),

    path('login/', LoginView.as_view(), name='user_login'),

]