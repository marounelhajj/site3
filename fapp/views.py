# fapp/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Person
from .forms import PersonForm

# READ + CREATE (two-in-one)
def person_list_create(request):
    if request.method == "POST":  # CREATE
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("person_list")  # back to list so you see it appear
    else:
        form = PersonForm()

    people = Person.objects.order_by("-id")
    return render(request, "fapp/person_list.html", {"form": form, "people": people})

# UPDATE
def person_update(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == "POST":
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect("person_list")
    else:
        form = PersonForm(instance=person)
    return render(request, "fapp/person_form.html", {"form": form, "person": person})

# DELETE
def person_delete(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == "POST":
        person.delete()
        return redirect("person_list")
    # Optional confirm page; or just delete via POST from the list:
    return render(request, "fapp/person_confirm_delete.html", {"person": person})
