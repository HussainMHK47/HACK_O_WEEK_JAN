def chatbot():
    print("Welcome to ABC Institute Chatbot")
    print("Ask me about timings, fees, courses, admission, placement, etc.")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ").lower()

        # Exit
        if user_input == "exit":
            print("Bot: Thank you for contacting ABC Institute. Have a great day!")
            break

        # Greetings
        elif user_input in ["hi", "hello", "hey"]:
            print("Bot: Hello! How can I help you today?")

        elif "good morning" in user_input:
            print("Bot: Good morning! How may I assist you?")

        elif "good evening" in user_input:
            print("Bot: Good evening! What information do you need?")

        # Basic polite responses
        elif "thank" in user_input:
            print("Bot: You're welcome! 😊")

        elif "bye" in user_input or "goodbye" in user_input:
            print("Bot: Goodbye! Feel free to ask anytime.")
            break

        # Institute FAQs
        elif "timing" in user_input or "time" in user_input:
            print("Bot: Our institute timing is 9 AM to 5 PM, Monday to Friday.")

        elif "fees" in user_input or "fee" in user_input:
            print("Bot: The course fees range from ₹40,000 to ₹80,000 per year.")

        elif "courses" in user_input or "course" in user_input:
            print("Bot: We offer CSE, IT, AI & ML, Mechanical, and Civil Engineering.")

        elif "admission" in user_input:
            print("Bot: Admission is based on entrance exam and merit list.")

        elif "eligibility" in user_input:
            print("Bot: Students must have passed 12th with PCM subjects.")

        elif "contact" in user_input or "phone" in user_input:
            print("Bot: You can contact us at +91-9876543210.")

        elif "email" in user_input:
            print("Bot: Our email ID is info@abcinstitute.edu")

        elif "address" in user_input or "location" in user_input:
            print("Bot: We are located in Nagpur, Maharashtra.")

        elif "hostel" in user_input:
            print("Bot: Yes, hostel facilities are available for boys and girls.")

        elif "bus" in user_input or "transport" in user_input:
            print("Bot: Transport facility is available from major city areas.")

        elif "holiday" in user_input:
            print("Bot: We follow government and university-approved holidays.")

        elif "exam" in user_input:
            print("Bot: Exams are conducted at the end of each semester.")

        elif "library" in user_input:
            print("Bot: Our library is open from 9 AM to 6 PM.")

        elif "placement" in user_input:
            print("Bot: Yes, we provide placement assistance with top companies.")

        elif "internship" in user_input:
            print("Bot: Internship opportunities are provided from 3rd year onward.")

        # Default
        else:
            print("Bot: Sorry, I didn't understand. Please ask about institute details.")

# Run chatbot
chatbot()
