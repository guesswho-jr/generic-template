from django.urls import path
from main_page import views
from django.http import HttpResponseForbidden,JsonResponse

def error(request,*args):
    return HttpResponseForbidden("Forbidden")

# def get_current_user(request):
#     if request.user.is_authenticated:
#         user_data = {
#             "is_authenticated" : request.user.is_authenticated,
#             "username" : request.user.username
#         }
#     else:
#         return HttpResponseForbidden("Forbidden")
    
urlpatterns = [
    path("get", views.CurrentUser.as_view(), name="Current user")
]
