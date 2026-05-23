from django.shortcuts import render

def index_main_check(request):
    return render(request, 'index_main_check.html')

def index_buyer(request):
    return render(request, 'index_buyer.html')

def index_seller(request):
    return render(request, 'index_seller.html')

def index_check(request):
    return render(request, 'index_check.html')

def finish_seller(request):
    return render(request, 'finish_seller.html')
    
def finish(request):
    return render(request, 'finish.html')

def forgot_password(request):
    return render(request, 'forgot_password.html')

def okay(request):
    return render(request, 'okay.html')

def okay_buyer(request):
    return render(request, 'okay_buyer.html')

def sign_in_buyer(request):
    return render(request, 'sign_in_buyer.html')

def sign_in_seller(request):
    return render(request, 'sign_in_seller.html')   

