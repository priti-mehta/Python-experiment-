from pathlib import Path

# Sample data (No CSV required)
tasks = [
    {
        "Task_ID": "TASK1",
        "Topic": "CSV Data Analysis",
        "Audience": "Students",
        "Task_Description": "Calculate average of a column",
        "Requirements": "Use pandas"
    },
    {
        "Task_ID": "TASK2",
        "Topic": "Temperature Conversion",
        "Audience": "Beginners",
        "Task_Description": "Convert Celsius to Fahrenheit",
        "Requirements": "Use formula"
    },
    {
        "Task_ID": "TASK3",
        "Topic": "Password Validation",
        "Audience": "Students",
        "Task_Description": "Check password strength",
        "Requirements": "Check uppercase, lowercase, digit, special character"
    }
]

templates = {
    "CSV Data Analysis": '''
import pandas as pd

def column_average(filename, column):
    data = pd.read_csv(filename)

    if column not in data.columns:
        raise ValueError("Column not found")

    values = pd.to_numeric(data[column], errors="coerce").dropna()

    if values.empty:
        raise ValueError("No numeric values available")

    return round(values.mean(), 2)
''',

    "Temperature Conversion": '''
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

temp = float(input("Enter temperature in Celsius: "))
print("Fahrenheit =", celsius_to_fahrenheit(temp))
''',

    "Password Validation": '''
def check_password(password):
    if (len(password) >= 8 and
        any(c.isupper() for c in password) and
        any(c.islower() for c in password) and
        any(c.isdigit() for c in password) and
        any(not c.isalnum() for c in password)):
        return True
    return False

pwd = input("Enter Password: ")

if check_password(pwd):
    print("Strong Password")
else:
    print("Weak Password")
'''
}

output_dir = Path("generated_technical_content")
output_dir.mkdir(exist_ok=True)

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")

for row in tasks:

    topic = row["Topic"]
    code = templates[topic]

    explanation = (
        f"Topic: {topic}\n"
        f"Audience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
    )

    file_stem = row["Task_ID"].lower()

    (output_dir / f"{file_stem}.py").write_text(code, encoding="utf-8")
    (output_dir / f"{file_stem}_notes.txt").write_text(explanation, encoding="utf-8")

    print(f"\nTask ID: {row['Task_ID']}")
    print("Topic:", topic)
    print("Saved:", f"{file_stem}.py", "and", f"{file_stem}_notes.txt")

print("\nTemplate-based generation completed.")