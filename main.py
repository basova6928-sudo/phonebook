from pprint import pprint
import re
import csv

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    phonebook_list = list(rows)

pprint(phonebook_list)

headers = phonebook_list[0]
data = phonebook_list[1:]
merged_contacts = {}

phone_pattern = re.compile(
    r'(\+7|8)[\s\-]?\(?(\d{3})\)?[\s\-]?(\d{3})[\s\-]?(\d{2})[\s\-]?(\d{2})'
    r'(?:[\s\-]*доб\.?\s*(\d+))?\s*.*'
)

def format_phone(phone):
    match = phone_pattern.search(phone)
    if match:
        city_code = match.group(2)
        group1 = match.group(3)
        group2 = match.group(4)
        group3 = match.group(5)
        extension = match.group(6)

        formatted = f"+7({city_code}){group1}-{group2}-{group3}"
        if extension:
            formatted += f" доб.{extension}"
        return formatted
    return phone  

for contact in data:
    full_name = " ".join(contact[:3]).split()
    if len(full_name) > 0:
        lastname = full_name[0]
    else:
        lastname = ""  

    if len(full_name) > 1:
        firstname = full_name[1]
    else:
        firstname = ""  

    if len(full_name) > 2:
        surname = full_name[2]
    else:
        surname = ""  

    organization = contact[3]
    position = contact[4]
    phone = contact[5]
    email = contact[6]

    if phone:
        phone = format_phone(phone)

    key = (lastname, firstname)

    if key in merged_contacts:
        existing = merged_contacts[key]
        merged_contacts[key] = [
            lastname,
            firstname,
            surname or existing[2],
            organization or existing[3],
            position or existing[4],
            phone or existing[5],
            email or existing[6]
        ]
    else:
        merged_contacts[key] = [lastname, firstname, surname, organization, position, phone, email]

phonebook_list = [headers] + list(merged_contacts.values())

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(phonebook_list)




