from django.shortcuts import redirect, render
from .forms import NameForm
from .models import UserName


def index(request):
    person = None
    if request.method == "POST":
        form = NameForm(request.POST)
        if form.is_valid():
            person = form.save()
            # После перенаправления обновление страницы не дублирует запись.
            return redirect(f"/?id={person.pk}")
    else:
        form = NameForm()
        identifier = request.GET.get("id", "")
        if identifier.isascii() and identifier.isdigit() and len(identifier) <= 18:
            person = UserName.objects.filter(pk=int(identifier)).first()
    return render(request, "greetings/index.html", {"form": form, "person": person})
