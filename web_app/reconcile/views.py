import math
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import AuditRun


def normalize_columns(df):
    df.columns = df.columns.str.strip().str.lower()
    COLUMN_ALIASES = {
        "status": ["status", "shipment status", "order status", "tracking status"],
        "forward_charge": ["forward_charge", "forward charge", "freight charge", "shipping charge"],
        "rto_charge": ["rto_charge", "rto charge", "return charge", "rto amount"],
        "order_id": ["channel order_id", "order_id", "order id", "channel order id", "reference no", "name"],
        "actual_weight_kg": ["weight(kg)", "actual_weight_kg", "actual weight", "product weight", "dead weight", "weight (kg)", "weight"],
        "billed_weight_kg": ["billed_weight_kg", "billed weight", "charged weight", "applied weight", "charged weight (kg)"],
        "cod_remitted": ["cod_remitted", "remitted amount", "cod remitted", "settled amount", "payout amount"],
        "cod_expected": ["cod_expected", "cod amount", "collectible amount", "order total", "total"],
    }
    rename_map = {}
    for canonical, aliases in COLUMN_ALIASES.items():
        for alias in aliases:
            if alias in df.columns:
                rename_map[alias] = canonical
                break
    return df.rename(columns=rename_map)


@login_required
def dashboard(request):
    results = None
    error = None
    if request.method == "POST":
        try:
            import pandas as pd
            orders_df = pd.read_csv(request.FILES["orders_file"])
            courier_df = pd.read_csv(request.FILES["courier_file"])
            orders_df = normalize_columns(orders_df)
            courier_df = normalize_columns(courier_df)
            df = pd.merge(orders_df, courier_df, on="order_id", how="inner")
            required = ["order_id", "actual_weight_kg", "billed_weight_kg", "cod_expected", "cod_remitted"]
            missing = [col for col in required if col not in df.columns]
            if missing:
                raise ValueError(f"Missing columns: {', '.join(missing)}")
            overweight_count = len(df[df["billed_weight_kg"] > df["actual_weight_kg"]])
            df["cod_diff"] = df["cod_expected"] - df["cod_remitted"]
            actual_slabs = (df["actual_weight_kg"] / 0.5).apply(math.ceil)
            billed_slabs = (df["billed_weight_kg"] / 0.5).apply(math.ceil)
            extra_slabs = (billed_slabs - actual_slabs).clip(lower=0)
            df["weight_overcharge_rs"] = extra_slabs * 40
            if "status" not in df.columns:
                df["status"] = "delivered"
            else:
                df["status"] = df["status"].astype(str).str.strip().str.lower()
            for col in ["forward_charge", "rto_charge"]:
                if col not in df.columns:
                    df[col] = 0.0
                else:
                    df[col] = df[col].fillna(0)
            df["rto_overcharge_rs"] = 0.0
            rto_mask = df["status"].str.contains("rto|return") & (df["rto_charge"] > df["forward_charge"])
            df.loc[rto_mask, "rto_overcharge_rs"] = df.loc[rto_mask, "rto_charge"] - df.loc[rto_mask, "forward_charge"]
            cancel_mask = df["status"].str.contains("cancel")
            df.loc[cancel_mask, "rto_overcharge_rs"] = df.loc[cancel_mask, "forward_charge"] + df.loc[cancel_mask, "rto_charge"]
            weight_df = df[df["weight_overcharge_rs"] > 0]
            cod_df = df[df["cod_diff"] > 0]
            rto_df = df[df["rto_overcharge_rs"] > 0]
            if request.POST.get("action") == "download":
                response = HttpResponse(
                    content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
                response["Content-Disposition"] = 'attachment; filename="courier_disputes.xlsx"'
                with pd.ExcelWriter(response, engine="openpyxl") as writer:
                    weight_df.to_excel(writer, sheet_name="Weight_Disputes", index=False)
                    cod_df.to_excel(writer, sheet_name="COD_Disputes", index=False)
                    rto_df.to_excel(writer, sheet_name="RTO_Disputes", index=False)
                return response

            missing_cod = df["cod_diff"].sum()
            weight_overcharge_total = df["weight_overcharge_rs"].sum()
            rto_overcharge_total = df["rto_overcharge_rs"].sum()
            total_recoverable = weight_overcharge_total + missing_cod
            total_recoverable = weight_overcharge_total + missing_cod + rto_overcharge_total
            AuditRun.objects.create(rto_overcharge_rs=rto_overcharge_total, weight_overcharge_rs=weight_overcharge_total, total_orders=len(df), user=request.user, weight_discrepancies=overweight_count, missing_cod=missing_cod)
            results = {"rto_overcharge_rs": rto_overcharge_total, "total_recoverable": total_recoverable, "weight_overcharge_rs": weight_overcharge_total, "weight_discrepancies": overweight_count, "missing_cod": missing_cod}
        except Exception as e:
            error = f"Upload failed: {e}"

    past_audits = AuditRun.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "reconcile/dashboard.html", {"results": results, "past_audits": past_audits, "error": error})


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
def download_sample_orders(request):
    csv_data = (
        "Channel Order ID,Weight (kg),Order Total\n"
        "ORD-101,0.4,1200\n"
        "ORD-102,0.8,1850\n"
        "ORD-103,0.3,950\n"
        "ORD-104,1.2,2400\n"
        "ORD-105,0.5,1500\n"
    )
    response = HttpResponse(csv_data, content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="sample_orders.csv"'
    return response

def download_sample_courier(request):
    csv_data = (
        "Channel Order ID,Charged Weight,Remitted Amount,Status,Forward Charge,RTO Charge\n"
        "ORD-101,0.9,1200,Delivered,60,0\n"
        "ORD-102,0.8,1850,RTO,60,110\n"
        "ORD-103,0.3,0,Delivered,50,0\n"
        "ORD-104,2.1,2400,Delivered,80,0\n"
        "ORD-105,0.5,1500,Cancelled,55,0\n"
    )
    response = HttpResponse(csv_data, content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="sample_courier_bill.csv"'
    return response
