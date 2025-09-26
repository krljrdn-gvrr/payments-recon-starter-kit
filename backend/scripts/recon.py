import pandas as pd

def reconcile(bank_file, system_file, output_file=None):
    bank = pd.read_csv(bank_file)
    system = pd.read_csv(system_file)
    merged = bank.merge(system, on="transaction_id", how="outer", indicator=True)

    matched = merged[merged["_merge"] == "both"]
    only_in_bank = merged[merged["_merge"] == "left_only"]
    only_in_system = merged[merged["_merge"] == "right_only"]

    summary = {
        "matched": len(matched),
        "only_in_bank": len(only_in_bank),
        "only_in_system": len(only_in_system),
    }

    if output_file:
        with pd.ExcelWriter(output_file, engine="xlsxwriter") as writer:
            matched.to_excel(writer, sheet_name="Matched", index=False)
            only_in_bank.to_excel(writer, sheet_name="Only in Bank", index=False)
            only_in_system.to_excel(writer, sheet_name="Only in System", index=False)

    return summary
