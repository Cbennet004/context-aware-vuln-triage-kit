import csv
from collections import Counter
import matplotlib.pyplot as plt

INPUT_FILE = "triaged_output.csv"
TEXT_REPORT = "priority_summary.txt"
CHART_FILE = "priority_counts.png"


def load_priority_labels(filename: str) -> list[str]:
    labels = []

    with open(filename, "r", newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        for row in reader:
            labels.append(row["Priority_Label"].strip().upper())

    return labels


def write_text_report(counts: Counter) -> None:
    total = sum(counts.values())

    with open(TEXT_REPORT, "w", encoding="utf-8") as outfile:
        outfile.write("AI-Assisted Vulnerability Risk Dashboard Summary\n")
        outfile.write("=" * 50 + "\n\n")
        outfile.write(f"Total Findings: {total}\n\n")

        for label in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
            outfile.write(f"{label}: {counts.get(label, 0)}\n")

        outfile.write("\nInterpretation:\n")
        outfile.write("- CRITICAL findings require immediate action.\n")
        outfile.write("- HIGH findings should be prioritized in the short term.\n")
        outfile.write("- MEDIUM findings require planned remediation.\n")
        outfile.write("- LOW findings may be monitored or bundled into later fixes.\n")


def create_chart(counts: Counter) -> None:
    labels = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    values = [counts.get(label, 0) for label in labels]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.title("Vulnerability Findings by Priority")
    plt.xlabel("Priority Label")
    plt.ylabel("Number of Findings")
    plt.tight_layout()
    plt.savefig(CHART_FILE)
    plt.close()


def main() -> None:
    labels = load_priority_labels(INPUT_FILE)
    counts = Counter(labels)

    write_text_report(counts)
    create_chart(counts)

    print(f"Dashboard summary written to {TEXT_REPORT}")
    print(f"Chart saved to {CHART_FILE}")


if __name__ == "__main__":
    main()