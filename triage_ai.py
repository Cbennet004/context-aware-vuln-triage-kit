import csv

print("Script started")

INPUT_FILE = "sample_findings.csv"
OUTPUT_FILE = "triaged_output.csv"


def map_asset_criticality(asset_name: str) -> int:
    critical_assets = {
        "Admin Portal",
        "Remote Access Gateway",
        "Customer Document Bucket"
    }
    high_assets = {
        "Internal Web Server",
        "CI/CD Service Account"
    }

    if asset_name in critical_assets:
        return 100
    if asset_name in high_assets:
        return 80
    return 50


def map_exploitability(known_exploit: str) -> int:
    if known_exploit.strip().lower() == "yes":
        return 100
    return 60


def map_exposure(exposure: str) -> int:
    exposure = exposure.strip().lower()

    if exposure == "internet-facing":
        return 100
    if exposure == "internal":
        return 50
    return 20


def assign_priority_label(score: int) -> str:
    if score >= 90:
        return "CRITICAL"
    if score >= 75:
        return "HIGH"
    if score >= 50:
        return "MEDIUM"
    return "LOW"


def calculate_priority(
    cvss_score: float,
    asset_score: int,
    exploit_score: int,
    exposure_score: int
) -> int:
    cvss_normalized = cvss_score * 10

    priority_score = (
        (cvss_normalized * 0.50) +
        (asset_score * 0.20) +
        (exploit_score * 0.20) +
        (exposure_score * 0.10)
    )

    return round(priority_score)


with open(INPUT_FILE, "r", newline="", encoding="utf-8") as infile, \
     open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:

    reader = csv.DictReader(infile)

    fieldnames = reader.fieldnames + [
        "Asset_Criticality_Score",
        "Exploitability_Score",
        "Exposure_Score",
        "Priority_Score",
        "Priority_Label"
    ]

    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        cvss_score = float(row["CVSS_Score"])
        asset_score = map_asset_criticality(row["Affected_Asset"])
        exploit_score = map_exploitability(row["Known_Exploit_Available"])
        exposure_score = map_exposure(row["Network_Exposure"])

        priority_score = calculate_priority(
            cvss_score=cvss_score,
            asset_score=asset_score,
            exploit_score=exploit_score,
            exposure_score=exposure_score
        )

        priority_label = assign_priority_label(priority_score)

        row["Asset_Criticality_Score"] = asset_score
        row["Exploitability_Score"] = exploit_score
        row["Exposure_Score"] = exposure_score
        row["Priority_Score"] = priority_score
        row["Priority_Label"] = priority_label

        writer.writerow(row)

print(f"Triage complete. Output written to {OUTPUT_FILE}")