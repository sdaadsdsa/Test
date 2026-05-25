from django.urls import path
from . import views

urlpatterns = [
    path('', views.chart_view),
    path('api/line-chart/', views.get_line_chart),
    path('api/bar-chart/', views.get_bar_chart),
]