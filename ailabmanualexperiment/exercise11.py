import pandas as pd

# Data directly in Python (no CSV required)
data = [
    {
        "Example_ID": 1,
        "Role": "Customer Support Agent",
        "Task": "Perform sentiment analysis",
        "Input_Text": "Excellent service and very helpful staff",
        "Technique": "Zero-Shot",
        "Example_Input": "",
        "Example_Output": ""
    },
    {
        "Example_ID": 2,
        "Role": "Customer Support Agent",
        "Task": "Perform sentiment analysis",
        "Input_Text": "Poor quality product",
        "Technique": "One-Shot",
        "Example_Input": "Great product",
        "Example_Output": "Positive"
    },
    {
        "Example_ID": 3,
        "Role": "Data Analyst",
        "Task": "Assign priority",
        "Input_Text": "Server unavailable",
        "Technique": "Few-Shot",
        "Example_Input": "",
        "Example_Output": ""
    }
]

df = pd.DataFrame(data)

positive_words = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
negative_words = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}

def sentiment_demo(sentence):
    words = set(sentence.lower().replace(".", "").replace(",", "").split())
    score = len(words & positive_words) - len(words & negative_words)

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

def construct_prompt(row):
    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]

    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"

    elif technique == "One-Shot":
        return (
            f"You are a {role}. {task}. Example: "
            f"{row['Example_Input']} -> {row['Example_Output']}. "
            f"New input: {text}"
        )

    elif technique == "Few-Shot":
        return (
            f"You are a {role}. {task}. Examples: "
            "Excellent service -> Positive; "
            "Poor quality -> Negative. "
            f"New input: {text}"
        )

    return f"Act as a {role}. {task}: {text}"

print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")

for _, row in df.iterrows():

    prompt = construct_prompt(row)

    if "sentiment" in row["Task"].lower():
        response = sentiment_demo(row["Input_Text"])

    elif "priority" in row["Task"].lower():
        response = "High" if "unavailable" in row["Input_Text"].lower() else "Low"

    else:
        response = "No Response"

    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
    print("Prompt:", prompt)
    print("Response:", response)

print("\nDemonstration Completed.")