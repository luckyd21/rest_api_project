from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter





router = DefaultRouter()
router.register('employees',views.EmployeeViewSet),
router.register('blogs',views.BlogViewSet),
router.register('comments',views.CommentViewSet)


urlpatterns = [

    path('students/', views.studentsView),
    path('students/<int:pk>/', views.studentsDetailView),

   # path('employees/', views.Employees.as_view()),
   # path('employees/<int:pk>/',views.EmployeesDetail.as_view()),

   path('', include(router.urls)),

   #path('blogs/', views.BlogView.as_view()),
  # path('comments/', views.CommentView.as_view()),
]