import tkinter as tk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ================= FAQ DATA =================
questions = [
    "college timing",
    "fees structure",
    "courses offered",
    "admission process",
    "contact number",
    "email address",
    "college location",
    "placement assistance"
]

answers = [
    "Our institute timing is 9 AM to 5 PM, Monday to Friday.",
    "The course fee is ₹1.8 lakh per year.",
    "We offer CSE, IT, AI & ML, Mechanical, and Civil Engineering.",
    "Admissions are based on entrance exam and merit list.",
    "Contact us at +91-9876543210.",
    "Email: info@abcinstitute.edu",
    "We are located in Nagpur, Maharashtra.",
    "Yes, we provide placement assistance."
]

# ================= TF-IDF MODEL =================
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def get_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    best_match = similarity.argmax()

    if similarity[0][best_match] > 0.3:
        return answers[best_match]
    else:
        return "Sorry, I couldn't understand your question."

# ================= GUI FUNCTIONS =================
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

# ================= GUI WINDOW =================
root = tk.Tk()
root.title("SYMBIOSIS NAGPUR - FAQ Chatbot")
root.geometry("450x500")

chat_box = tk.Text(root, state=tk.DISABLED, wrap=tk.WORD)
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, width=40)
entry.pack(padx=10, pady=5)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(pady=5)

root.mainloop()
