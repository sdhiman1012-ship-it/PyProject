import random
from faker import Faker


def generate_account_name():

    name = Faker()
    first_names = ["Alice11", "Bob12", "Charlie14", "Diana15"]
    last_names = ["SmithL", "LJohnson", "William", "Browny"]

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)
    return f"{first_name} {last_name}"


def generate_contact_name():
    first_names = ["Alice11", "Bob11", "Charlie11", "Diana11"]
    last_names = ["Smith", "Johnson", "Williams", "Brown"]

    contact_first_names = random.choice(first_names)
    contact_last_names = random.choice(last_names)
    return f"{contact_first_names} {contact_last_names}"


def generate_email():
    last_names = ["Smith21", "Johnson22", "Williams23", "Brown24"]
    email_id = random.choice(last_names) + '@gmail.com'
    return f"{email_id}"


class names:
    generate_account_name()
    generate_contact_name()
    generate_email
