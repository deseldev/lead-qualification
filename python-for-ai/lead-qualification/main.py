from csv import DictReader, DictWriter
from scorer import score_lead


def read_csv(leads_csv):
    with open(leads_csv, mode="r", newline="") as file:
        csv_reader = DictReader(file)
        leads = [row for row in csv_reader]
    return leads


def score_leads(leads_list):
    scored_leads = []
    for lead in leads_list:
        try:
            result = score_lead(lead)

            combined = {**lead, **result}
            scored_leads.append(combined)
        except Exception as e:
            print(f"Failed to score {lead.get('Company', 'unknown')}: {e}")
    return scored_leads


def export_to_csv(scored_leads, filename):
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        fieldnames = scored_leads[0].keys() if scored_leads else []
        writer = DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(scored_leads)


if __name__ == "__main__":
    leads = read_csv("leads.csv")
    scored = score_leads(leads)
    export_to_csv(scored, "scored_leads.csv")
    for s in scored:
        print(s)
