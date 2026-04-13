import json
from pydantic import BaseModel

VALID_STATUSES = ["new", "contacted", "qualified", "won", "lost"]

class Lead(BaseModel):
    id: int
    company_name: str
    contact_name: str
    email: str
    status: str

def load_leads():
    try:
        with open('leads.json', 'r') as data:
            leads = json.load(data)
            return [Lead(**lead) for lead in leads]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_leads(leads: list[Lead]):
    with open('leads.json', 'w') as data:
        json.dump([lead.model_dump() for lead in leads], data, indent=4)

def generate_lead_id(leads: list[Lead]):
    if not leads:
        return 1
    return max(lead.id for lead in leads) + 1

def add_lead(leads: list[Lead]):
    company_name = input("Company Name: ").strip()
    if not company_name:
        print("Company name is required\n")
        return

    contact_name = input("Contact Name: ").strip()
    if not contact_name:
        print("Contact name is required\n")
        return

    email = input("Email: ").strip()
    if not email:
        print("Email is required\n")
        return

    if any(lead.email == email and lead.contact_name == contact_name and lead.company_name == company_name for lead in leads):
        print("Lead already exists\n")
        return

    lead = Lead(
        id=generate_lead_id(leads),
        company_name=company_name,
        contact_name=contact_name,
        email=email,
        status="new"
    )

    leads.append(lead)
    save_leads(leads)

    print(f"Lead added with id: {lead.id}\n")

def show_leads(leads: list[Lead]):
        if leads:
            for lead in leads:
                print(f"lead id: {lead.id}, company name: {lead.company_name}, contact name: {lead.contact_name}, email: {lead.email}, status: {lead.status}")
        else:
            print("No leads found")
        print("")


def search_lead_by_company_name(leads: list[Lead]):
    company_name = input("Enter the company name to search: ")
    found = [lead for lead in leads if lead.company_name.strip().casefold() == company_name.strip().casefold()]

    if not found:
        return "Lead not found"
    else:
        lead_ids = ", ".join(str(lead.id) for lead in found)
        return f"Found {len(found)} lead(s) for company name {company_name} Lead_id's: {lead_ids}\n"

def change_lead_status(leads: list[Lead]):
    try:
        lead_id = int(input("Enter the lead id to change the status: ").strip())
        lead = next((lead for lead in leads if lead.id == lead_id), None)

        if lead:
            print(f"Company Name: {lead.company_name}, Current status: {lead.status}")
            new_status = input("Enter the new status: ").strip().casefold()

            if new_status in VALID_STATUSES:
                lead.status = new_status
                save_leads(leads)
                print(f"Lead status changed to: {new_status}\n")

            else:
                print("Invalid status. Please enter 'new', 'contacted', 'qualified', 'won', or 'lost'.\n")

        else:
            print("Lead not found\n")

    except ValueError:
        print("Invalid input. Please enter a valid integer.\n")

def remove_lead(leads: list[Lead]):
    try:
        lead_id = int(input("Enter the lead id to remove: ").strip())
        lead_to_remove = (next((lead for lead in leads if lead_id == lead.id), None))

        if lead_to_remove:
            leads.remove(lead_to_remove)
            save_leads(leads)

            print(f"Lead with id {lead_id} removed\n")

        else:
            print("Lead not found\n")

    except ValueError:
        print("Invalid input. Please enter a valid integer.\n")


def menu(leads: list[Lead]):
    print("Welcome to the Lead Management System")
    print("------------------------------------")
    while True:
        print("1. Add a new lead")
        print("2. Show all leads")
        print("3. Search for a lead by company name")
        print("4. Change the status of a lead")
        print("5. Remove a lead")
        print("6. Exit\n")

        input_choice = input("Enter your choice: ")

        if input_choice == "1":
            add_lead(leads)
        elif input_choice == "2":
            show_leads(leads)
        elif input_choice == "3":
            print(search_lead_by_company_name(leads))
        elif input_choice == "4":
            change_lead_status(leads)
        elif input_choice == "5":
            remove_lead(leads)
        elif input_choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


def main():
    leads = load_leads()

    menu(leads)

if __name__ == "__main__":
    main()

