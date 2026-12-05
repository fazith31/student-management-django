from django.shortcuts import render,redirect
from .models import students

def home(request):
    all_students = students.objects.all()
    return render(request,"home.html",
    {
        "students": all_students
    }
    )
def add_students(request):
    if request.method == "POST":
        name= request.POST['name']
        age= request.POST['age']
        attendance = request.POST.get('attendance', 0)
        students.objects.create(
            name=name,
            age=age,
            attendance=attendance
        )
        return redirect('/')
    return render(request,"add_student.html")
def student_detail(request, id):
    student = students.objects.get(id=id)
    return render(request,"student_detail.html",
    {
        'student': student
    }
    )

def edit_student(request,id):
    student= students.objects.get(id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.attendance = request.POST.get('attendance', 0)
        student.save()
        return redirect('/')
    return render(request,"edit_student.html",
    {
        'student' : student
    })

def delete_student(request,id):
    student = students.objects.get(id=id)
    student.delete()
    return redirect('/')
    


