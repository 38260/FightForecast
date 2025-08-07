# tasks/urls.py
from django.urls import path, re_path
from . import views

app_name = 'flight'

urlpatterns = [
    # Create a task
    path('geoCoordMap', views.geoCoordMap, name='geoCoordMap'),
    path('routes', views.routes, name='routes'),
    path('map/form', views.mapForm, name='mapForm'),
    path('details/predication',views.predication,name='predication'),
    path('RouteProfile',views.RouteProfile,name='routeProfile'),
    path('lineChartData',views.SearchAirlinenum,name='searchAirline'),
    path('popularData/Flights',views.popularDataFlight,name='popularDataflights'),
    path('popularData/Planes',views.popularDataAirport,name='popularDataAirplanes'),
    path('searchAirLine', views.searchflight, name='searchAirline')
]
