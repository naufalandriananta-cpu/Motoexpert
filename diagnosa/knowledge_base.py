from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


def load_data():
    gejala = pd.read_csv(DATA_DIR / "gejala.csv", encoding="utf-8-sig")
    diagnosis = pd.read_csv(DATA_DIR / "diagnosis.csv", encoding="utf-8-sig")
    aturan = pd.read_csv(DATA_DIR / "aturan.csv", encoding="utf-8-sig")
    pengujian = pd.read_csv(DATA_DIR / "pengujian.csv", encoding="utf-8-sig")

    return gejala, diagnosis, aturan, pengujian


def diagnose(selected_codes):
    gejala, diagnosis, aturan, pengujian = load_data()

    selected = set(selected_codes)
    results = []

    for _, rule in aturan.iterrows():
        required = [
            item.strip()
            for item in str(rule["gejala_required"]).split(";")
            if item.strip()
        ]

        if required and set(required).issubset(selected):
            dcode = str(rule["kode_diagnosis"])

            drow = diagnosis[
                diagnosis["kode_diagnosis"].astype(str) == dcode
            ]

            if drow.empty:
                continue

            drow = drow.iloc[0]

            results.append({
                "kode_rule": str(rule["kode_rule"]),
                "kode_diagnosis": dcode,
                "nama_diagnosis": drow["nama_diagnosis"],
                "deskripsi": drow["deskripsi"],
                "gejala_required": required,
            })

    return results


def run_test_cases():
    gejala, diagnosis, aturan, pengujian = load_data()

    results = []

    for _, test in pengujian.iterrows():
        selected = [
            item.strip()
            for item in str(test["gejala_input"]).split(";")
            if item.strip()
        ]

        actual = diagnose(selected)

        found_rules = [item["kode_rule"] for item in actual]
        found_diagnoses = [item["kode_diagnosis"] for item in actual]

        rule_expected = str(test["rule_expected"])
        diagnosis_expected = str(test["diagnosis_expected"])

        passed = (
            rule_expected in found_rules
            and diagnosis_expected in found_diagnoses
        )

        results.append({
            "kode_test": str(test["kode_test"]),
            "gejala_input": selected,
            "rule_expected": rule_expected,
            "rule_found": found_rules,
            "diagnosis_expected": diagnosis_expected,
            "diagnosis_found": found_diagnoses,
            "status": "LULUS" if passed else "GAGAL",
        })

    total = len(results)
    passed_count = sum(
        1 for item in results if item["status"] == "LULUS"
    )
    failed_count = total - passed_count

    accuracy = (passed_count / total * 100) if total else 0

    summary = {
        "total": total,
        "passed": passed_count,
        "failed": failed_count,
        "accuracy": accuracy,
    }

    return results, summary