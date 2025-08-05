from faker import Faker
fake = Faker()


url = "https://qa-desk.stand.praktikum-services.ru/"
email = fake.email()
password = "qwerty12341809"

email_invalid = "test986"

email_existing_user = "test554@mail.ru"
