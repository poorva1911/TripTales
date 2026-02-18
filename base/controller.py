from django.shortcuts import render,redirect

# from .models import CategoryVO
from .models import LoginVO
from .models import SigninVO

def home(request):
    return render(request, 'index.html')

def index(request):
    return render(request, 'index.html')


def deal(request):
    return render(request, 'deal.html')
    

def signin(request):
    if request.method == 'POST':
        login_vo=LoginVO()
        
        login_vo.username=request.POST.get("username")
        
        login_vo.password=request.POST.get("password")
        confirm_password = request.POST.get("confirm-password")
        login_vo.confirm_password=request.POST.get("confirm-password")
        if login_vo.password != confirm_password:
            return render(request, 'signin.html', {'error': 'Passwords do not match'})
        if LoginVO.objects.filter(username=login_vo.username).exists():
            return render(request, 'signin.html', {"error": "Username is already in use"})

        
        
        login_vo.save()
        
        signin_vo = SigninVO()
        signin_vo.username = login_vo.username
        signin_vo.email = request.POST.get("email")
        signin_vo.password = login_vo.password
        signin_vo.signin_username_id = login_vo  # Establish the foreign key relationship
        signin_vo.save()
        
        # return redirect('login')    # Redirect to login page on successful signup

    return render(request, 'signin.html')
        
    
def login(request):
        if request.method == 'POST':
            username = request.POST.get("username")
            password = request.POST.get("password")

            
            # Check if the username exists in LoginVO
            login_vo = LoginVO.objects.filter(username=username, password=password).first()
            if login_vo.username == username:
                

            # If valid, fetch additional user details from SigninVO
                signin_vo = SigninVO.objects.get(signin_username_id=login_vo.username_id)

            # Pass user details to a welcome page
                return render(request, 'welcome.html', {'user': signin_vo})
            
            else:
                return render(request, 'login.html', {'error': 'Invalid username or password.'})
            

        
            # Handle case where username/password is incorrect
           

        return render(request, 'login.html')
            