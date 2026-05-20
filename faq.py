from tkinter import *
from tkinter import scrolledtext
from nltk.metrics.distance import edit_distance
import nltk

# Download punkt
nltk.download('punkt')

# FAQ Data
faq_data = {

    "what is ai": "AI stands for Artificial Intelligence.",

    "what is machine learning": "Machine Learning is a subset of AI that allows systems to learn from data.",

    "what is deep learning": "Deep Learning is an advanced type of Machine Learning using neural networks.",

    "what is python": "Python is a popular programming language used in AI and web development.",

    "who developed python": "Python was developed by Guido van Rossum.",

    "what is chatbot": "A chatbot is a software application that communicates with users.",

    "what is nlp": "NLP means Natural Language Processing.",

    "what is data science": "Data Science is the study of data analysis and prediction.",

    "what is computer vision": "Computer Vision helps computers understand images and videos.",

    "what is tensorflow": "TensorFlow is an AI and Machine Learning framework developed by Google.",

    "what is pandas": "Pandas is a Python library used for data analysis.",

    "what is numpy": "NumPy is a Python library used for numerical calculations.",

    "what is java": "Java is an object-oriented programming language.",

    "what is c++": "C++ is a programming language widely used for system programming and game development.",

    "what is cloud computing": "Cloud computing provides computing services over the internet.",

    "what is cyber security": "Cyber security protects systems and networks from attacks.",

    "what is database": "A database is used to store and manage data.",

    "what is sql": "SQL stands for Structured Query Language.",

    "what is html": "HTML is used to create webpages.",

    "what is css": "CSS is used to style webpages.",

    "what is javascript": "JavaScript is used to make websites interactive.",

    "what is react": "React is a JavaScript library used for frontend development.",

    "what is github": "GitHub is a platform used for storing and managing code repositories.",

    "what is api": "API stands for Application Programming Interface.",

    "what is operating system": "An operating system manages computer hardware and software.",

    "what is linux": "Linux is an open-source operating system.",

    "what is windows": "Windows is an operating system developed by Microsoft.",

    "what is internet": "The internet is a global network connecting millions of computers.",

    "what is wifi": "WiFi is a wireless networking technology.",

    "what is algorithm": "An algorithm is a step-by-step procedure to solve a problem.",

    "what is programming": "Programming is the process of writing computer instructions.",

    "what is software": "Software is a collection of programs used to perform tasks.",

    "what is hardware": "Hardware refers to the physical parts of a computer.",

    "what is ram": "RAM is temporary memory used by a computer while running programs.",

    "what is cpu": "CPU is the brain of the computer that performs calculations.",

    "what is gpu": "GPU is used for graphics processing and AI tasks.",

    "what is web development": "Web development is the process of creating websites.",

    "what is app development": "App development is the process of creating mobile or desktop applications.",

    "what is artificial neural network": "Artificial Neural Network is a computing system inspired by the human brain.",

    "what is robotics": "Robotics involves designing and building robots.",

    "what is automation": "Automation uses technology to perform tasks automatically.",

    "what is blockchain": "Blockchain is a secure distributed digital ledger technology.",

    "what is virtual reality": "Virtual Reality creates immersive digital environments.",

    "what is augmented reality": "Augmented Reality overlays digital content on the real world.",

    "what is iot": "IoT means Internet of Things where devices communicate through the internet.",

    "what is ethical hacking": "Ethical hacking is legal testing of systems for security vulnerabilities.",

    "what is firebase": "Firebase is a backend platform developed by Google.",

    "what is flask": "Flask is a lightweight Python web framework.",

    "what is django": "Django is a high-level Python web development framework."

}

# Chatbot Response Function
def get_response(user_input):
    user_input = user_input.lower()

    best_match = None
    lowest_distance = float('inf')

    for question in faq_data.keys():
        distance = edit_distance(user_input, question)

        if distance < lowest_distance:
            lowest_distance = distance
            best_match = question

    if lowest_distance < 15:
        return faq_data[best_match]
    else:
        return "Sorry, I don't understand your question."

# Send Message Function
def send_message():
    user_message = entry_box.get()

    if user_message.strip() == "":
        return

    # User Message
    chat_area.config(state=NORMAL)
    chat_area.insert(END, "You: " + user_message + "\n", "user")

    # Bot Response
    response = get_response(user_message)
    chat_area.insert(END, "Bot: " + response + "\n\n", "bot")

    chat_area.config(state=DISABLED)
    chat_area.yview(END)

    entry_box.delete(0, END)

# Main Window
root = Tk()
root.title("AI FAQ Chatbot")
root.geometry("700x600")
root.config(bg="#141E30")

# Header Frame
header = Frame(root, bg="#1F4068", height=80)
header.pack(fill=X)

title = Label(
    header,
    text="🤖 AI FAQ Chatbot",
    font=("Helvetica", 24, "bold"),
    bg="#1F4068",
    fg="white"
)
title.pack(pady=20)

# Chat Frame
chat_frame = Frame(root, bg="#141E30")
chat_frame.pack(pady=10)

# Chat Area
chat_area = scrolledtext.ScrolledText(
    chat_frame,
    wrap=WORD,
    width=75,
    height=22,
    font=("Arial", 12),
    bg="#0F3460",
    fg="white",
    insertbackground="white",
    bd=0
)
chat_area.pack()

chat_area.tag_config("user", foreground="#00FFCC", font=("Arial", 12, "bold"))
chat_area.tag_config("bot", foreground="#FFD369", font=("Arial", 12))

chat_area.config(state=DISABLED)

# Bottom Frame
bottom_frame = Frame(root, bg="#141E30")
bottom_frame.pack(pady=15)

# Entry Box
entry_box = Entry(
    bottom_frame,
    width=40,
    font=("Arial", 14),
    bg="#EEEEEE",
    fg="black",
    bd=3
)
entry_box.grid(row=0, column=0, padx=10)

# Send Button
send_button = Button(
    bottom_frame,
    text="Send",
    font=("Arial", 13, "bold"),
    bg="#00ADB5",
    fg="white",
    padx=15,
    pady=5,
    activebackground="#08D9D6",
    command=send_message
)
send_button.grid(row=0, column=1)

# Footer
footer = Label(
    root,
    text="VertexMind AI Internship Project",
    font=("Arial", 10),
    bg="#141E30",
    fg="white"
)
footer.pack(side=BOTTOM, pady=10)

# Run App
root.mainloop()