# internships/urls.py
from django.urls import path

from .views import InternshipRequestListCreateView, InternshipRequestDetailView
from .views_apiview import InternshipRequestListAPIView

urlpatterns = [
    path('api/v1/internships/', InternshipRequestListCreateView.as_view(),
         name='internship-list-create'),
    path('api/v1/internships/<int:pk>/', InternshipRequestDetailView.as_view(),
         name='internship-detail'),
    # Part 3 explicit APIView version, kept for comparison
    path('api/v0/internships/', InternshipRequestListAPIView.as_view(),
         name='internship-list-apiview'),
]
