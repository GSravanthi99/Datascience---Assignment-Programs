emails = ['venkatnarayana@gmail.com', 'obulreddy@okkadu.in', 'gopichandhjayam.com', 'singhamsurya@tamilNaducom']
for email in emails:
    if '@' not in email or '.com' not in email:
        continue
    print(email)