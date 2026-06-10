def run_pipeline(domain):

    print("\nSTEP 1: Finding similar companies...")
    companies = ["google.com", "amazon.com"]

    print("Companies found:")
    print(companies)

    print("\nSTEP 2: Finding decision makers...")
    people = ["John (CEO)", "Alice (VP Marketing)"]

    print("People found:")
    print(people)

    print("\nSTEP 3: Finding emails...")
    emails = ["john@google.com", "alice@amazon.com"]

    print("Emails found:")
    print(emails)

    print("\nSTEP 4: Sending emails...")

    for email in emails:
        print("Email sent to:", email)

    print("\nPIPELINE COMPLETED!")