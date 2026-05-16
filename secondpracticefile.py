import json


def main():
    people = []

    for i in range(1, 6):
        print(f"\nPerson {i}")
        name = input("What is your name? ")
        age = input("How old are you? ")
        birth_place = input("Where were you born? ")

        person_data = {
            "name": name,
            "age": age,
            "birth_place": birth_place,
        }
        people.append(person_data)

    print("\nCollected data for all 5 people:")
    for idx, person in enumerate(people, start=1):
        print(f"Person {idx}: {person}")

    with open("people_data.json", "w", encoding="utf-8") as json_file:
        json.dump(people, json_file, indent=2)

    print("\nSaved collected data to people_data.json")


if __name__ == "__main__":
    main()
