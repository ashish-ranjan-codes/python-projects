# Self intro script generator

import datetime

name = input("What is your name? ").strip()
age = input("How old are you? ").strip()
city = input("What's your city? ").strip()
profession = input("What's your profession? ").strip()
favorite_hobby = input("What's your favorite hobby? ").strip()

intro_script = (
    f"Hello! My name is {name} and I am a {profession}.\n I live in {city}."
    f"I am {age} years old and my favorite hobby is {favorite_hobby}."
    f"\nNice to meet you!"
)

border = "*" * 60
current_date = datetime.date.today()
intro_script += f"\n\nLogged on...{current_date}"

output = f"{border}\n{intro_script}\n{border}"
print(f"\n{output}")
