from django.shortcuts import render, redirect

from cricketapp.forms import StudentForm, CollegeForm
from cricketapp.models import Student, College, School


# Create your views here.
def function1(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student.html')
    return render(request,'index.html',{'form':form})


def function2(request):
    data=Student.objects.all()
    return render(request,'student.html',{'data':data})

def function3(request):
    form = CollegeForm()
    if request.method == 'POST':
        form = CollegeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student')

    data=College.objects.all()
    return render(request,'college.html',{'form':form,'data':data})


def function4(request):
    data=School.objects.all()
    return render(request,'School.html',{'data':data})


def student_edit(request,id):
    data=Student.objects.get(id=id)
    form = StudentForm(instance=data)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('student')
    return render(request, 'student_edit.html', {'form':form})


def student_delete(request,id):
    data=Student.objects.get(id=id)
    data.delete()
    return redirect('student')












