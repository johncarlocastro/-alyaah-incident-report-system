def submit_report(reports, next_id):
    """ACTION: Submit a new report with automatic status assignment."""
    print("\n=== SUBMIT NEW REPORT ===")

    reporter = input("Enter reporter name: ").strip()
    incident = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ").strip().lower()
    priority = input("Enter priority (low / medium / high): ").strip().lower()
    description = input("incident description: ").strip()
    evidence_input = input("Is there evidence attached? (yes/no): ").strip().lower()
    evidence = evidence_input == "yes"
    valid_types = ["lost id", "room issue", "lab equipment damage", "bullying"]

    if incident not in valid_types:
        status = "Rejected"
    elif len(description) < 10:
        status = "Needs Revision"
    elif priority == "high" and evidence:
        status = "For Review"
    else:
        status = "On Progress"

    report = {
        "id": next_id, "reporter_name": reporter, "incident_type": incident,"priority": priority,
        "description": description,"evidence": evidence, "status": status
    }
    reports.append(report)
    print(f"Report submitted successfully. Assigned Report ID: {next_id}")
    print(f"Current Status: {status}")
    return next_id + 1

def review_reports(reports):
    "ACTION: Display all submitted reports."
    print("\n=== ALL SUBMITTED REPORTS ===")
    if not reports:
        print("No reports have been submitted yet.")
        return
    
    for r in reports:
        print(f"Report ID: {r['id']}")
        print(f"Reporter Name: {r['reporter_name']}")
        print(f"Incident Type: {r['incident_type']}")
        print(f"Priority: {r['priority']}")
        print(f"Description: {r['description']}")
        print(f"Evidence Attached: {r['evidence']}")
        print(f"Current Status: {r['status']}")
        print()
def update_status(reports):
    """ACTION: Manually change the status of an existing report."""
    print("\n=== UPDATE REPORT STATUS ===")
    if not reports:
        print("No reports to update.")
        return  
    for r in reports:
        print(f"Report ID: {r['id']}")
        print(f"Reporter Name: {r['reporter_name']}")
        print(f"Incident Type: {r['incident_type']}")
        print(f"Priority: {r['priority']}")
        print(f"Description: {r['description']}")
        print(f"Evidence Attached: {r['evidence']}")
        print(f"Current Status: {r['status']}")
        print()
def count_reports(reports):
    """ACTION: Count reports by status (For Review, Completed, On Progress)."""
    print("\n=== REPORT STATUS COUNTS ===")
    for_review = sum(1 for r in reports if r["status"] == "For Review")
    completed = sum(1 for r in reports if r["status"] == "Completed")
    on_progress = sum(1 for r in reports if r["status"] == "On Progress")

    print(f"For Review: {for_review}")
    print(f"Completed: {completed}")
    print(f"On Progress: {on_progress}")

def main():
    """Main menu system for the incident report application."""
    reports = []
    next_id = 1
    
    while True:
        print("\n=== INCIDENT REPORT SYSTEM ===")
        print("1. Submit New Report")
        print("2. View All Reports")
        print("3. Update Report Status")
        print("4. Count Reports by Status")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            next_id = submit_report(reports, next_id)
        elif choice == "2":
            review_reports(reports)
        elif choice == "3":
            update_status(reports)
        elif choice == "4":
            count_reports(reports)
        elif choice == "5":
            print("\nExiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()