from django.shortcuts import render
from app.models import studentform

# Create your views here.
def studentformviews(request):
    if request.method == 'POST':
        name= request.POST['name']
        age= request.POST['age']
        email= request.POST['email']
        phone= request.POST['phone']
        address= request.POST['address']
        gender= request.POST['gender']
        studentform.objects.create(name=name,age=age,email=email,phone=phone,address=address,gender=gender)
        print(f"Saving: {name}, {age}, {email}, {phone}, {address}, {gender}")
    


    return render(request,'student_form.html')

