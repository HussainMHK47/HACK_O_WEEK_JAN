import tkinter as tk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ================= FAQ DATA =================
faq_data = {
    "timing": "Our institute timing is 9 AM to 5 PM, Monday to Friday.",
    "fees": "The course fee is ₹1.8 lakh per year.",
    "courses": "We offer CSE, IT, AI & ML, Mechanical, and Civil Engineering.",
    "admission": "Admissions are based on entrance exam and merit list.",
    "contact": "Contact us at +91-9876543210.",
    "email": "Email: info@abcinstitute.edu",
    "location": "We are located in Nagpur, Maharashtra.",
    "placement": "Yes, we provide placement assistance."
}

questions = list(faq_data.keys())
answers = list(faq_data.values())

# ================= SYNONYM DICTIONARY =================
synonyms = {
    "fees": ["fees", "fee", "tuition", "payment", "cost"],
    "timing": ["timing", "time", "hours"],
    "admission": ["admission", "apply", "enroll"],
    "courses": ["courses", "branches", "programs"],
    "contact": ["contact", "phone", "number"],
    "email": ["email", "mail"],
    "location": ["location", "address", "where"],
    "placement": ["placement", "job", "career"]
}

# ================= PREPROCESSING =================
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    tokens = text.split()
    return " ".join(tokens)

# ================= RULE-BASED + SYNONYM MATCH =================
def rule_based_response(user_input):
    for key, words in synonyms.items():
        for word in words:
            if word in user_input:
                return faq_data[key]
    return None

# ================= TF-IDF MODEL =================
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def tfidf_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    best_match = similarity.argmax()

    if similarity[0][best_match] > 0.3:
        return answers[best_match]
    return None

# ================= INTENT CLASSIFICATION =================
intents = {
    "admission": ["admission", "apply", "enroll"],
    "exam": ["exam", "test", "schedule"],
    "hostel": ["hostel", "room", "stay"],
    "scholarship": ["scholarship", "financial"],
    "timetable": ["timetable", "schedule"]
}

def intent_classifier(user_input):
    for intent, keywords in intents.items():
        for word in keywords:
            if word in user_input:
                return intent
    return "unknown"

# ================= MAIN RESPONSE FUNCTION =================
def get_response(user_input):
    clean_input = preprocess(user_input)

    # 1️⃣ Rule-based + Synonyms
    response = rule_based_response(clean_input)
    if response:
        return response

    # 2️⃣ TF-IDF Retrieval
    response = tfidf_response(clean_input)
    if response:
        return response

    # 3️⃣ Intent fallback
    intent = intent_classifier(clean_input)
    if intent != "unknown":
        return f"Your query relates to **{intent}**. Please contact the office for details."

    return "Sorry, I couldn't understand your question."

# ================= GUI =================
def send_message():
    user_text = entry.get()
    if user_text.strip() == "":
        return

    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, "You: " + user_text + "\n")
    response = get_response(user_text)
    chat_box.insert(tk.END, "Bot: " + response + "\n\n")
    chat_box.config(state=tk.DISABLED)
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("SYMBIOSIS NAGPUR - Smart FAQ Chatbot")
root.geometry("480x520")

chat_box = tk.Text(root, state=tk.DISABLED, wrap=tk.WORD)
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, width=45)
entry.pack(padx=10, pady=5)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(pady=5)

root.mainloop()
