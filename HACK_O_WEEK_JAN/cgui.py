import customtkinter as ctk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ================= UI THEME SETTINGS =================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ================= FAQ DATA =================
faq_data = {
    "timing": "Our institute timing is 9 AM to 5 PM, Monday to Friday.",
    "fees": "The course fee is ₹1.8 lakh per year.",
    "courses": "We offer CSE, IT, AI & ML, Mechanical, and Civil Engineering.",
    "admission": "Admissions are based on entrance exam and merit list.",
    "contact": "Contact us at +91-9876543210.",
    "email": "Email: info@abcinstitute.edu",
    "location": "We are located in Nagpur, Maharashtra.",
    "placement": "Yes, we provide placement assistance.",
    "uniform": "Yes, wearing the college uniform is compulsory for all students."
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
    "placement": ["placement", "job", "career"],
    "uniform": ["uniform", "dress", "dress code", "mandatory dress", "college uniform"]
}

# ================= PREPROCESSING =================
def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text

# ================= RULE-BASED =================
def rule_based_response(user_input):
    for key, words in synonyms.items():
        for word in words:
            if word in user_input:
                return faq_data[key]
    return None

# ================= TF-IDF =================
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

# ================= MAIN RESPONSE =================
def get_response(user_input):
    clean_input = preprocess(user_input)

    response = rule_based_response(clean_input)
    if response:
        return response

    response = tfidf_response(clean_input)
    if response:
        return response

    intent = intent_classifier(clean_input)
    if intent != "unknown":
        return f"Your query relates to {intent}. Please contact the office."

    return "Sorry, I couldn't understand your question."

# ================= GUI =================
def send_message():
    user_text = entry.get()
    if not user_text.strip():
        return

    chat_box.configure(state="normal")
    chat_box.insert("end", f"You: {user_text}\n")
    response = get_response(user_text)
    chat_box.insert("end", f"Bot: {response}\n\n")
    chat_box.configure(state="disabled")
    chat_box.see("end")
    entry.delete(0, "end")

# ================= WINDOW =================
root = ctk.CTk()
root.title("SYMBIOSIS NAGPUR – Smart FAQ Chatbot")
root.geometry("520x600")

chat_box = ctk.CTkTextbox(
    root,
    width=480,
    height=420,
    font=("Segoe UI", 13)
)
chat_box.pack(padx=15, pady=15)
chat_box.configure(state="disabled")

entry = ctk.CTkEntry(
    root,
    width=420,
    height=40,
    placeholder_text="Type your question here...",
    font=("Segoe UI", 13)
)
entry.pack(padx=15, pady=10)

send_button = ctk.CTkButton(
    root,
    text="Send",
    width=140,
    height=40,
    font=("Segoe UI", 13),
    command=send_message
)
send_button.pack(pady=10)

root.mainloop()
