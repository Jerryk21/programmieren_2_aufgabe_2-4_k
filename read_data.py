import json
from unicodedata import name

file = open("data/person_db.json")

person_data = json.load(file)

person_data

def load_person_data():
    """A Function that knows where the person database is and returns a dictionary with the persons"""
    file = open("data/person_db.json")
    person_data = json.load(file)
    return person_data


def get_person_list(person_data):
    person_list = []

    for person in person_data:
        person_list.append(person["firstname"] + " " + person["lastname"])
    return person_list


    
def find_person_data_by_name(suchstring):
    person_data = load_person_data()

    if not suchstring:
        return None

    two_names = suchstring.split()

    if len(two_names) < 2:
        return None

    vorname = two_names[0]
    nachname = two_names[1]

    for eintrag in person_data:
        if (eintrag["firstname"] == vorname and eintrag["lastname"] == nachname):
            return eintrag

    return {}

