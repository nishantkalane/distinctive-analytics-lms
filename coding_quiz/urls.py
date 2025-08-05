from django.urls import path
from . import views

app_name = 'coding_quiz'

urlpatterns = [
    # Quiz management
    path('', views.quiz_list, name='quiz_list'),
    path('quiz/<slug:slug>/', views.quiz_detail, name='quiz_detail'),
    path('quiz/<slug:slug>/start/', views.start_quiz, name='start_quiz'),
    path('quiz/<slug:slug>/submit/', views.submit_quiz, name='submit_quiz'),
    path('quiz/<slug:slug>/results/', views.quiz_results, name='quiz_results'),
    
    # Challenge views
    path('quiz/<slug:quiz_slug>/challenge/<int:challenge_number>/', 
         views.challenge_view, name='challenge_view'),
    
    # AJAX endpoints
    path('api/run-code/', views.run_code, name='run_code'),
    path('api/submit-solution/', views.submit_solution, name='submit_solution'),
]
