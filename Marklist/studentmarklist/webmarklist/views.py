from django.shortcuts import render
from .models import Student


def calculate_grade(mark):
    if mark > 90:
        return "A"
    elif mark > 80:
        return "B"
    elif mark > 70:
        return "C"
    elif mark > 60:
        return "D"
    elif mark >= 50:
        return "E"
    else:
        return "Fail"


def index(request):

    # Default: no data
    data = None

    if request.method == "POST":
        name = request.POST.get("name")
        register = request.POST.get("register")
        tamil = int(request.POST.get("tamil"))
        english = int(request.POST.get("english"))

        tamil_grade = calculate_grade(tamil)
        english_grade = calculate_grade(english)
        total = tamil + english

        # Save into database
        student = Student.objects.create(
            name=name,
            register=register,
            tamil=tamil,
            english=english,
            tamil_grade=tamil_grade,
            english_grade=english_grade,
            total=total
        )
        student.save()

        # Pass data to template
        data = {
            "name": name,
            "register": register,
            "tamil": tamil,
            "english": english,
            "tamil_grade": tamil_grade,
            "english_grade": english_grade,
            "total": total
        }

    return render(request, "index.html", {"data": data})
