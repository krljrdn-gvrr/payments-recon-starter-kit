from django.shortcuts import render
from django.http import JsonResponse, FileResponse

import os
import pandas as pd
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

from scripts.recon import reconcile

UPLOAD_DIR = os.path.join(settings.BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

def health(request):
    return JsonResponse({"status": "ok"})

@csrf_exempt
def upload_and_reconcile(request):
    if request.method == "POST":
        bank_file = request.FILES.get("bank")
        system_file = request.FILES.get("system")

        if not bank_file or not system_file:
            return JsonResponse({"error": "Both bank and system files are required"}, status=400)

        bank_path = os.path.join(UPLOAD_DIR, bank_file.name)
        system_path = os.path.join(UPLOAD_DIR, system_file.name)

        # Save uploaded files
        with open(bank_path, "wb+") as f:
            for chunk in bank_file.chunks():
                f.write(chunk)
        with open(system_path, "wb+") as f:
            for chunk in system_file.chunks():
                f.write(chunk)

        # Run reconciliation
        output_file = os.path.join(UPLOAD_DIR, "recon_results.xlsx")
        summary = reconcile(bank_path, system_path, output_file=output_file)

        return JsonResponse({
            "summary": summary,
            "output_file": output_file
        })

    return JsonResponse({"error": "POST required"}, status=405)

def download_result(request):
    file_path = os.path.join(UPLOAD_DIR, "recon_results.xlsx")
    return FileResponse(
        open(file_path, "rb"),
        as_attachment=True,
        filename="recon_results.xlsx"
    )



def upload_page(request):
    return render(request, "upload.html")

