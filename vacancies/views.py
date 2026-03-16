from django.shortcuts import get_object_or_404, render
from .models import Teacher

def teacher_list(request):
    q = request.GET.get("q", "").strip()

    teachers = Teacher.objects.all()

    if q:
        teachers = teachers.filter(
            first_name__icontains=q
        ) | teachers.filter(
            last_name__icontains=q
        ) | teachers.filter(
            subject__icontains=q
        )

    return render(request, "vacancies/teacher_list.html", {
        "teachers": teachers,
        "q": q
    })


def teacher_detail(request, teacher_id: int):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    return render(request, "vacancies/teacher_detail.html", {
        "teacher": teacher
    })