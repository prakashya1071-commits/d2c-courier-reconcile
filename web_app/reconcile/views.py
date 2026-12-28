from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse  
from .models import AuditRun
import pandas as pd
from django.shortcuts import render

@login_required
def dashboard(request):
        def signup(request):
            if request.method == "POST":
                form = UserCreationForm(request.POST)
                if form.is_valid():
                    user = form.save()
                    login(request, user)
                    return redirect("dashboard")
            else:
                form = UserCreationForm()
            return render(request, "registration/signup.html", {"form": form})
       
        results = None
        error = None  
        if request.method == "POST":
            try:
                orders_df = pd.read_csv(request.FILES["orders_file"])
                courier_df = pd.read_csv(request.FILES["courier_file"])
                df = pd.merge(orders_df, courier_df, on="order_id", how="inner")
                overweight_count = len(df[df["billed_weight_kg"]>df["actual_weight_kg"]])
                df["cod_diff"] = df["cod_expected"] - df["cod_remitted"]
                disputes_df = df[(df["billed_weight_kg"] > df["actual_weight_kg"]) | (df["cod_diff"] > 0)]
                if request.POST.get("action") == "download":
                    response = HttpResponse(
                        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
                    response["Content-Disposition"] = 'attachment; filename="courier_disputes.xlsx"'
                    disputes_df.to_excel(response, index=False)
                    return response

                missing_cod = df["cod_diff"].sum()
                AuditRun.objects.create(total_orders=len(df), user=request.user, weight_discrepancies=overweight_count, missing_cod=missing_cod)
                results = {"weight_discrepancies": overweight_count, "missing_cod": missing_cod}
            except Exception as e:
                error = f"Upload failed: {e}"
           
        past_audits = AuditRun.objects.filter(user=request.user).order_by("-created_at")
        return render(request,"reconcile/dashboard.html", {"results": results, "past_audits": past_audits, "error" : error})
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})

