emails = ['venkatnarayana@gmail', 'obulreddy@okkadu.in', 'gopichandhjayam.com', 'singhamsurya@tamilNaducom']
for email in emails:
    if '@' in email and '.' in email.split('@')[1]:
        print(email)