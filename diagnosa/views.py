from django.shortcuts import render
from .knowledge_base import load_data, diagnose, run_test_cases


def index(request):
    gejala, diagnosis, aturan, pengujian = load_data()

    results = []
    selected_codes = []

    if request.method == "POST":
        selected_codes = request.POST.getlist("gejala")

        if selected_codes:
            results = diagnose(selected_codes)

    context = {
        "gejala": gejala.to_dict(orient="records"),
        "selected_codes": selected_codes,
        "results": results,
    }

    return render(request, "index.html", context)


def testing(request):
    results, summary = run_test_cases()

    context = {
        "test_results": results,
        "summary": summary,
    }

    return render(request, "testing.html", context)