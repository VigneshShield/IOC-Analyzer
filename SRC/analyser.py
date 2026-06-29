import csv
def load_database():
    database = []

    with open("../data/ioc_database.csv", mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            database.append(row)

    return database
def search_ioc(database, user_input) :
    for row in database:
        if row["IOC"] == user_input:
            return row
    return None

database = load_database()
user_input = input("Enter IOC: ")
result = search_ioc(database,user_input)

if result:

    print("\nIOC Found\n")

    print("IOC :", result["IOC"])

    print("Type :", result["Type"])

    print("Threat :", result["Threat"])

    print("Severity :", result["Severity"])

    print("MITRE :", result["MITRE"])

    print("Recommendation :", result["Recommendation"])

else:

    print("\nIOC not found in database.")
    