from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseForbidden
from django.contrib.auth import login,logout,authenticate
from .forms import Login,Register,PasswordDone
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
import django
from .forms import UserCreationForm
from django.utils import timezone
from django.core.validators import validate_email
from django.db.utils import IntegrityError
from django.views import View
from django.utils.http import urlsafe_base64_encode
from .models import UserProfile
import re
from django.core.exceptions import ValidationError
import json
import secrets
from django.core.mail import send_mail,BadHeaderError
from django.contrib.auth.forms import PasswordResetForm
from django.template.loader import render_to_string
from django.db.models.query_utils import Q
from django.contrib.auth.tokens import default_token_generator



def LoginView(request):
    return render(request,"loginact/login.html")

def RegisterView(request):
    return render(request,"loginact/register.html")


counter=5
def authman(request):
    global counter
    if request.method == "POST":
        form = Login(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request=request,username=username,password=password)
            if user is not None:
                if counter > 0:
                    login(request,user)
                
                    return HttpResponse(json.dumps({
                       "type":"SUCCESS"
                    }))
                else:
                    return HttpResponse(json.dumps({
                        "type":"ERROR",
                        "content":"You attempted a lot of times."
                    }))
            else:
                counter = counter - 1
                if counter>0:
                    return HttpResponse(json.dumps({
                        "type":"ERROR",
                        "content":"Invalid credentials"
                    }))
                else:
                    logout(request)
                    return HttpResponse(json.dumps({
                        "type":"ERROR",
                        "content":"No more trials"
                    }))
        else:
            return HttpResponse("Error occured")
    else:
        return render(request,"loginact/login.html")


def Logout(request):
    logout(request)
    return redirect("homepage")


def addnew(request):
    if request.method == "POST":
        form = Register(request.POST)
        if form.is_valid():
            if request.POST["password"]==request.POST["cpassword"] and "checkbox" in request.POST:
                username = form.cleaned_data["username"]
                password = form.cleaned_data["password"]
                fname,lname = form.cleaned_data["fname"].split(" ")
                try:
                    g=validate_email(form.cleaned_data["email"])
                except ValidationError:
                    return HttpResponse("Bad email")
                if g==None:
                    email = form.cleaned_data["email"] 
                try:
                    user = UserProfile.objects.create_user(
                        username=username,
                        password=password,
                        first_name=fname,
                        last_name=lname,
                        email=email
                    )
                    user.is_staff=False
                    user.isFirstTime = True
                    login(request,user)
                    return HttpResponse(json.dumps({"type":"SUCCESS"}))
                except IntegrityError:
                    return HttpResponse("You've already logged in.")
            else:
                return HttpResponse("Your credentials are not complete")
        else:
            return HttpResponse("Your credentials are not correct")
    else:
        return render(request,"loginact/register.html")



def done(request):
    return render(request,"loginact/password_reset_confirm.html")


class Forgot(View):
    def __init__(self,*args, **kwargs):
        self.time = timezone.now()
    random = secrets.token_urlsafe(64)
    form_class = PasswordResetForm
    token_gen = default_token_generator
    def tokenizer(self,user):
        if type(user) == UserProfile:
            token = self.token_gen.make_token(user)
            ret = []
            ret.append(token)
            usr = urlsafe_base64_encode(user.username.encode())
            ret.append(usr)
            random = self.random
            ret.append(random)
            return '$'.join(ret)
        return None
    def post(self,request,*args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            email_ = form.cleaned_data.get("email")
            if email_:
                EMAIL_REGEX = r"""(?:[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*|"(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21\x23-\x5b\x5d-\x7f]|\\[\x01-\x09\x0b\x0c\x0e-\x7f])*")@(?:(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?|\[(?:(?:(2(5[0-5]|[0-4][0-9])|1[0-9][0-9]|[1-9]?[0-9]))\.){3}(?:(2(5[0-5]|[0-4][0-9])|1[0-9][0-9]|[1-9]?[0-9])|[a-z0-9-]*[a-z0-9]:(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21-\x5a\x53-\x7f]|\\[\x01-\x09\x0b\x0c\x0e-\x7f])+)\])"""
                email = re.match(EMAIL_REGEX,email_)
                if email:
                    email = email.group()
                    user = UserProfile.objects.get(Q(email=email))
                    subject = "Password reset requested"
                    template = "loginact/presetemail.txt"
                    token = self.tokenizer(user)             
                    c = {
                        'protocol':'http',
                        'email':user.email,
                        'domain':'localhost:8000',
                        'token':token
                    }
                    theemail = render_to_string(template,c)
                    try:
                        send_mail(subject,"","admin@localhost",[user.email],html_message=theemail)
                    except BadHeaderError:
                        return HttpResponse(json.dumps({
                            'value':'An error occured. Sorry for the inconvinience.'
                        }))
        return HttpResponse("")      
user = None
class Hurray(Forgot):
    def __init__(self):
        self.tokner = default_token_generator
        self.form = PasswordDone
        self.form1 = UserCreationForm
    def get(self,request,*args, **kwargs):
        token = kwargs.get("token")
        token = token.split('$')
        tok = token[0]
        uidb64=token[1]
        self.user = urlsafe_base64_decode(uidb64).decode()
        self.user = UserProfile.objects.get(username=self.user)
        global user
        user = self.user
        random = super().random
        random_ = token[2]  
        checker = self.tokner.check_token(self.user,tok)
        if checker:
            if random == random_:
                c = {
                    "user":self.user,
                    "form":self.form1(request.POST)
                }
                return render(request,"loginact/homepage.html")
            else:
                return HttpResponseForbidden("Forbidden")
        else:
                return HttpResponseForbidden('Forbidden')

    def post(self,request,*args, **kwargs):
        new_password= request.POST["password"]
        global user
        user.set_password(new_password)
        user.save()
        del user
        return redirect("/home")
def wordlist(request):
    if request.method == "POST":
        list_ = open("pw2check.txt",'r').read()
        data = tuple(list_.split('\n'))
        password = request.POST['password']
        if request.POST['password']:
            if password not in data:
                return HttpResponse(json.dumps({
                    'type':'success'
                }))
            else:
                return HttpResponse(json.dumps({
                    'type':'error'
                }))
            
        else:
            return HttpResponse("ERROR")

def dev(request):
    return render(request,"loginact/home.html")
