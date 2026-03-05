from django.urls import path
from karokiapp import views

urlpatterns=[
     path('',views.home,name='my_home'),
     path('nav/',views.nav,name='my_nav'),
     path('rec/',views.rec,name='my_rec')


]