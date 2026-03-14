# ============================================================
# CHALLENGE 12: Complete after Lesson 12
# ============================================================
# This challenge uses the pharmacy_claims.csv dataset.
# Apply everything you learned in Lesson 12!
# Run the lesson first, then come back here.
# ============================================================

import pandas as pd
import sqlite3
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
claims = pd.read_csv(os.path.join(DATA_DIR, "pharmacy_claims.csv"))
patients = pd.read_csv(os.path.join(DATA_DIR, "patients.csv"))
drugs = pd.read_csv(os.path.join(DATA_DIR, "drug_formulary.csv"))
pharmacies = pd.read_csv(os.path.join(DATA_DIR, "pharmacies.csv"))

# Open-ended challenge: No auto-checker for these.
# Instead, try to answer each question and verify your results make sense.

# ============================================================
# FINAL CHALLENGE: Build Your Own Analysis Pipeline
# ============================================================
# This is your capstone. Build a COMPLETE pipeline that:
#
# 1. Loads all 4 CSVs into a SQLite database
# 2. Uses SQL to create an enriched claims view (all tables joined)
# 3. Uses Pandas to add calculated columns and clean data
# 4. Generates at least 3 summary reports:
#    a. Cost by therapeutic category with % of total
#    b. Top 20 high-cost patients with their details
#    c. Denial analysis — denial rate by drug, sorted by rate descending
# 5. Exports each report to a CSV file
# 6. Prints a formatted summary to the console
#
# Make it look professional. This is portfolio-worthy code.
# Push it to your GitHub when you're done!
# ============================================================

# Write your code below:
import pandas as pd
import sqlite3
import os

# ============================================================
# SUNSHINE'S PHARMACY CLAIMS ANALYSIS PIPELINE
# Healthcare Data Analytics Portfolio Project
# ============================================================

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

print("=" * 60)
print("PHARMACY CLAIMS ANALYSIS PIPELINE")
print("=" * 60)

# ============================================================
# STEP 1: Load all CSVs
# ============================================================
print("\n📂 Loading data...")
claims = pd.read_csv(os.path.join(DATA_DIR, "pharmacy_claims.csv"))
patients = pd.read_csv(os.path.join(DATA_DIR, "patients.csv"))
drugs = pd.read_csv(os.path.join(DATA_DIR, "drug_formulary.csv"))
pharmacies = pd.read_csv(os.path.join(DATA_DIR, "pharmacies.csv"))
print(f"✅ Loaded: {len(claims)} claims, {len(patients)} patients, "
      f"{len(drugs)} drugs, {len(pharmacies)} pharmacies")

# ============================================================
# STEP 2: Load into SQLite and create enriched view
# ============================================================
print("\n🗄️  Building database...")
conn = sqlite3.connect(":memory:")
claims.to_sql("claims", conn, index=False, if_exists="replace")
patients.to_sql("patients", conn, index=False, if_exists="replace")
drugs.to_sql("drugs", conn, index=False, if_exists="replace")
pharmacies.to_sql("pharmacies", conn, index=False, if_exists="replace")

enriched = pd.read_sql("""
    SELECT 
        c.claim_id, c.fill_date, c.drug_name, c.ingredient_cost,
        c.claim_status, c.denial_reason, c.days_supply,
        c.member_copay, c.plan_paid, c.daw_code,
        p.first_name, p.last_name, p.plan_type, p.state,
        d.therapeutic_category, d.formulary_tier, 
        d.prior_auth_required,
        ph.pharmacy_name, ph.pharmacy_type, ph.network_status,
        CASE 
            WHEN ingredient_cost < 50 THEN 'Low'
            WHEN ingredient_cost <= 500 THEN 'Medium'
            ELSE 'High'
        END as cost_category,
        CASE
            WHEN d.formulary_tier >= 3 AND c.ingredient_cost > 500 THEN 'HIGH'
            WHEN d.formulary_tier >= 3 OR c.ingredient_cost > 200 THEN 'MEDIUM'
            ELSE 'LOW'
        END as risk_flag
    FROM claims c
    JOIN patients p ON c.patient_id = p.patient_id
    JOIN drugs d ON c.drug_name = d.drug_name
    JOIN pharmacies ph ON c.pharmacy_id = ph.pharmacy_id
""", conn)
conn.close()

print(f"✅ Enriched dataset: {enriched.shape[0]} rows, {enriched.shape[1]} columns")

# ============================================================
# STEP 3: Clean and add calculated columns
# ============================================================
print("\n🧹 Cleaning data...")
enriched["denial_reason"] = enriched["denial_reason"].fillna("N/A")
enriched["fill_date"] = pd.to_datetime(enriched["fill_date"])
enriched["month"] = enriched["fill_date"].dt.to_period("M")
print("✅ Data cleaned")

# ============================================================
# STEP 4A: Report — Cost by therapeutic category
# ============================================================
print("\n📊 Generating Report 1: Cost by Therapeutic Category...")
total_cost = enriched["ingredient_cost"].sum()
category_report = (
    enriched.groupby("therapeutic_category")["ingredient_cost"]
    .sum()
    .reset_index()
    .rename(columns={"ingredient_cost": "total_cost"})
)
category_report["pct_of_total"] = (
    (category_report["total_cost"] / total_cost * 100).round(2)
)
category_report = category_report.sort_values("total_cost", ascending=False)
category_report["total_cost"] = category_report["total_cost"].round(2)

print(category_report.to_string(index=False))
category_report.to_csv(
    os.path.join(DATA_DIR, "report_cost_by_category.csv"), index=False
)
print("✅ Exported: report_cost_by_category.csv")

# ============================================================
# STEP 4B: Report — Top 20 high cost patients
# ============================================================
print("\n📊 Generating Report 2: Top 20 High-Cost Patients...")
patient_report = (
    enriched.groupby(["first_name", "last_name", "plan_type"])
    .agg(
        total_cost=("ingredient_cost", "sum"),
        claim_count=("claim_id", "count"),
        high_risk_claims=("risk_flag", lambda x: (x == "HIGH").sum())
    )
    .reset_index()
    .nlargest(20, "total_cost")
    .round(2)
)

print(patient_report.to_string(index=False))
patient_report.to_csv(
    os.path.join(DATA_DIR, "report_top20_patients.csv"), index=False
)
print("✅ Exported: report_top20_patients.csv")

# ============================================================
# STEP 4C: Report — Denial analysis by drug
# ============================================================
print("\n📊 Generating Report 3: Denial Analysis by Drug...")
denial_report = (
    enriched.groupby("drug_name")
    .agg(
        total_claims=("claim_id", "count"),
        denied_claims=("claim_status", lambda x: (x == "Denied").sum()),
        total_cost=("ingredient_cost", "sum")
    )
    .reset_index()
)
denial_report["denial_rate_pct"] = (
    (denial_report["denied_claims"] / denial_report["total_claims"] * 100).round(2)
)
denial_report = denial_report[denial_report["denied_claims"] > 0].sort_values(
    "denial_rate_pct", ascending=False
)
denial_report["total_cost"] = denial_report["total_cost"].round(2)

print(denial_report.to_string(index=False))
denial_report.to_csv(
    os.path.join(DATA_DIR, "report_denial_analysis.csv"), index=False
)
print("✅ Exported: report_denial_analysis.csv")

# ============================================================
# STEP 5: Final console summary
# ============================================================
print("\n" + "=" * 60)
print("PIPELINE SUMMARY")
print("=" * 60)
print(f"Total Claims Processed:     {len(enriched):,}")
print(f"Total Cost:                 ${enriched['ingredient_cost'].sum():,.2f}")
print(f"Average Cost Per Claim:     ${enriched['ingredient_cost'].mean():,.2f}")
print(f"Total Plan Paid:            ${enriched['plan_paid'].sum():,.2f}")
print(f"Total Member Copay:         ${enriched['member_copay'].sum():,.2f}")
print(f"Denied Claims:              {(enriched['claim_status'] == 'Denied').sum()}")
print(f"High Risk Claims:           {(enriched['risk_flag'] == 'HIGH').sum()}")
print(f"Prior Auth Required Claims: {(enriched['prior_auth_required'] == 'Yes').sum()}")
print(f"Out of Network Claims:      {(enriched['network_status'] == 'Out-of-Network').sum()}")
print("=" * 60)
print("\n🌟 Pipeline complete! Reports exported to data/ folder.")
print("github.com/SunshineKeys")
