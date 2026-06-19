from django.urls import path
from .views import login, register, home, profile, aboutus, contactus

urlpatterns = [
    path('', view=login, name="login"),
    path('register/', view=register, name="register"),
    path('home/', view=home, name="home"),
    path('profile/', view=profile, name="profile"),
    path('aboutus/', view=aboutus, name="aboutus"),
    path('contactus/', view=contactus, name="contactus"),
]