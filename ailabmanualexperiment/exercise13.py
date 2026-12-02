import re

# Study Materials Database
study_materials = [
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Machine Learning",
        "Explanation": "Machine Learning enables computers to learn from data and make predictions.",
        "Keywords": "machine learning data model training",
        "Quiz_Question": "What is Machine Learning?",
        "Difficulty": "Easy",
        "Answer": "A technique that allows computers to learn from data."
    },
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Neural Networks",
        "Explanation": "Neural Networks are inspired by the structure of the human brain.",
        "Keywords": "neural network deep learning neurons",
        "Quiz_Question": "What inspired Neural Networks?",
        "Difficulty": "Medium",
        "Answer": "The human brain."
    },
    {
        "Topic": "Artificial Intelligence",
        "Concept": "Natural Language Processing",
        "Explanation": "NLP helps computers understand and process human language.",
        "Keywords": "nlp language text speech chatbot",
        "Quiz_Question": "What does NLP stand for?",
        "Difficulty": "Easy",
        "Answer": "Natural Language Processing."
    }
]

# Function to split text into words
def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", text.lower()))

# Function to find matching material
def retrieve_material(query):
    query_words = tokenize(query)

    best_match = None
    highest_score = 0

    for material in study_materials:

        searchable_text = (
            material["Topic"] + " "
            + material["Concept"] + " "
            + material["Explanation"] + " "
            + material["Keywords"]
        )

        material_words = tokenize(searchable_text)

        score = len(query_words & material_words)

        if score > highest_score:
            highest_score = score
            best_match = material

    return best_match, highest_score

# Study Assistant Function
def study_assistant(query):

    material, score = retrieve_material(query)

    if material is None or score == 0:
        print("No matching material found.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic      :", material["Topic"])
    print("Concept    :", material["Concept"])
    print("Explanation:", material["Explanation"])

    print("\n----- QUICK QUIZ -----")
    print("Question   :", material["Quiz_Question"])
    print("Difficulty :", material["Difficulty"])
    print("Answer     :", material["Answer"])

# Display available concepts
print("Available Concepts:")
for item in study_materials:
    print("-", item["Concept"])

# User input
query = input("\nEnter a topic or concept to study: ")

study_assistant(query)

print("\nStudy Assistant Session Completed.")
