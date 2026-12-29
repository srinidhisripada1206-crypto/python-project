import pandas as pd
import json
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup

# -------- TEXT FILE --------
print("----- TEXT FILE -----")
try:
    with open("sample.txt", "r") as f:
        text = f.read()
        print(text)
        if text.strip() == "":
            print("Text file is empty")
except FileNotFoundError:
    print("sample.txt not found")

# -------- CSV FILE --------
print("\n----- CSV FILE -----")
try:
    df = pd.read_csv("students.csv")
    print(df)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("Duplicate Rows:", df.duplicated().sum())
except FileNotFoundError:
    print("students.csv not found")

# -------- HTML FILE --------
print("\n----- HTML FILE -----")
try:
    with open("sample.html", "r") as f:
        soup = BeautifulSoup(f, "html.parser")

    title = soup.title.string if soup.title else "No Title"
    print("Title:", title)

    for p in soup.find_all("p"):
        print("Paragraph:", p.text)

    if not soup.find_all("p"):
        print("No paragraphs found")
except FileNotFoundError:
    print("sample.html not found")

# -------- XML FILE --------
print("\n----- XML FILE -----")
try:
    tree = ET.parse("students.xml")
    root = tree.getroot()

    for student in root.findall("student"):
        name = student.findtext("name")
        age = student.findtext("age")

        print("Name:", name)
        print("Age:", age)

        if not name:
            print("Missing Name")
        if not age:
            print("Missing Age")
except FileNotFoundError:
    print("students.xml not found")

# -------- JSON FILE --------
print("\n----- JSON FILE -----")
try:
    with open("students.json", "r") as f:
        data = json.load(f)

    for student in data:
        print(student)

        if not student.get("name"):
            print("Missing Name")
        if not student.get("age"):
            print("Missing Age")
except FileNotFoundError:
    print("students.json not found")

    