from django.shortcuts import render

# Create your views here.
def index(request):
    if request.method == 'POST':
        fullname=request.POST.get('fname')
        email=request.POST.get('eid')
        phone=request.POST.get('pno')
        print(fullname)
        print(email)
        print(phone)
    return render(request,'index1.html')
