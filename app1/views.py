from django.shortcuts import render,redirect
from .models import Note
# Create your views here.

def home(request):
    notes=Note.objects.all()    
    notes_dict={
        "notes":notes
    }
    return render(request,'home.html',notes_dict)

def create_note(request):
    if request.method=="POST":
        title=request.POST.get('title')
        content=request.POST.get('content')
        Note.objects.create(
            title=title,content=content
        )
        return redirect('/home')
    return render(request,'create_note.html')


def delete_note(request,id):
    note=Note.objects.get(id=id)
    note.delete()
    return redirect('/home')


def edit_note(request,id):
    note=Note.objects.get(id=id)
    data={"note":note}
    if request.method=="POST":
        note.title=request.POST.get('title')
        note.content=request.POST.get('content')
        note.save()
        return redirect('/home')

    return render(request,'edit_note.html',data)