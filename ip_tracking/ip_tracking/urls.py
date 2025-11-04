from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.anonymous_login_view, name='anon-login'),
    path('secure-login/', views.SecureLoginView.as_view(), name='secure-login'),
    path('ip_tracking/', include('ip_tracking.urls')),

]
