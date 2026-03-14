# 🏥 Pharmacy Claims Analysis Pipeline
### Healthcare Data Analytics Portfolio Project
**by Sunshine | github.com/SunshineKeys**

---

## Overview

A complete end-to-end data analytics pipeline built on real-world pharmacy claims data. This project demonstrates the full analyst workflow: raw data ingestion, multi-table SQL joins, Pandas-based transformation, risk stratification, and exportable business reports — the kind of pipeline used daily in Medicaid managed care and pharmacy benefit management environments.

Built by a Python developer in transition with 7+ years of pharmacy technician experience and a background in Iowa Medicaid claims reconciliation and variance analysis.

---

## What This Pipeline Does

- Loads and validates **500 pharmacy claims** across 4 relational tables
- Builds a **SQLite in-memory database** and executes multi-table JOIN queries
- Enriches the dataset with **calculated fields**: cost categories, risk flags, denial rates
- Generates **3 audit-ready reports** exported as CSV
- Prints a **formatted executive summary** to the console

---

## Data Sources

| File | Description | Records |
|------|-------------|---------|
| `pharmacy_claims.csv` | Claim-level transaction data | 500 |
| `patients.csv` | Member demographics and plan type | 100 |
| `drug_formulary.csv` | Formulary tier, cost, and PA requirements | 50 |
| `pharmacies.csv` | Pharmacy network and type | 20 |

> Data is synthetic but structurally mirrors real PBM/Medicaid claims environments.

---

## Reports Generated

### 📊 Report 1: Cost by Therapeutic Category
Total spend and percentage of overall cost broken down by therapeutic category.

**Key Finding:** Autoimmune (50.59%) and Oncology (37.72%) account for nearly 90% of all pharmacy spend — consistent with real-world specialty drug cost drivers.

### 👤 Report 2: Top 20 High-Cost Patients
Patient-level aggregation showing total spend, claim count, and high-risk claim volume.

**Key Finding:** Top patient generated $105,869 across 7 claims with 4 high-risk flags — a chart review candidate in any audit workflow.

### 🚩 Report 3: Denial Analysis by Drug
Denial rate per drug sorted descending, with total cost context.

**Key Finding:** Naltrexone (40%) and Tramadol (36%) show the highest denial rates — consistent with real-world utilization management patterns for controlled substances.

---

## Pipeline Summary Output

```
Total Claims Processed:     500
Total Cost:                 $1,645,914.60
Average Cost Per Claim:     $3,291.83
Total Plan Paid:            $1,626,197.82
Total Member Copay:         $20,942.12
Denied Claims:              47
High Risk Claims:           153
Prior Auth Required Claims: 251
Out of Network Claims:      251
```

---

## Risk Stratification Logic

Claims are assigned a risk flag based on formulary tier and cost:

| Flag | Criteria |
|------|----------|
| 🔴 HIGH | Tier ≥ 3 AND cost > $500 |
| 🟡 MEDIUM | Tier ≥ 3 OR cost > $200 |
| 🟢 LOW | All other claims |

---

## Tech Stack

- **Python 3.x**
- **Pandas** — data manipulation, merging, aggregation
- **SQLite3** — in-memory relational database, multi-table JOINs
- **CSV** — report export

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/SunshineKeys/healthcare-claims-pipeline

# Install dependencies
pip install pandas

# Run the pipeline
python pharmacy_claims_pipeline.py
```

---

## Background

This project was built as part of a self-directed Python and data analytics curriculum focused on healthcare domain applications. The data model mirrors real PBM and Medicaid managed care environments, and the analytical outputs reflect the kinds of reports used in utilization management, fraud/waste/abuse auditing, and plan performance monitoring.

The domain knowledge behind this project comes from 7+ years of pharmacy operations experience and direct work with Iowa Medicaid claims reconciliation and variance analysis — giving the analysis real-world grounding beyond the code itself.

---

## Author

**Sunshine**
Python Developer in Transition | Healthcare Data Analyst | 7+ years Pharmacy & Medicaid Claims Experience
[GitHub](https://github.com/SunshineKeys)
