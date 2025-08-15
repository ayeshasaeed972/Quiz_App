from flask import Flask, render_template, request

app = Flask(__name__)

# Pakistan quiz questions 
quiz = [
    {
        "question": "When did Pakistan gain independence?",
        "options": ["14 August 1947", "23 March 1940", "15 August 1947"],
        "answer": "14 August 1947"
    },
    {
        "question": "Who was the founder of Pakistan?",
        "options": ["Allama Iqbal", "Liaquat Ali Khan", "Quaid-e-Azam Muhammad Ali Jinnah"],
        "answer": "Quaid-e-Azam Muhammad Ali Jinnah"
    },
    {
        "question": "What is the national language of Pakistan?",
        "options": ["Punjabi", "Urdu", "Sindhi"],
        "answer": "Urdu"
    },
    {
        "question": "Which is the highest mountain in Pakistan?",
        "options": ["K2", "Nanga Parbat", "Mount Everest"],
        "answer": "K2"
    },
    {
        "question": "What is the national flower of Pakistan?",
        "options": ["Rose", "Jasmine", "Tulip"],
        "answer": "Jasmine"
    },
    {
        "question": "Which city is called the 'City of Lights'?",
        "options": ["Lahore", "Karachi", "Islamabad"],
        "answer": "Karachi"
    },
    {
        "question": "When was the first constitution of Pakistan implemented?",
        "options": ["1949", "1956", "1973"],
        "answer": "1956"
    },
    {
        "question": "Who wrote the national anthem of Pakistan?",
        "options": ["Hafeez Jullundhri", "Allama Iqbal", "Faiz Ahmed Faiz"],
        "answer": "Hafeez Jullundhri"
    },
    {
        "question": "Which river is called the lifeline of Pakistan?",
        "options": ["Indus", "Chenab", "Jhelum"],
        "answer": "Indus"
    },
    {
        "question": "What is the national sport of Pakistan?",
        "options": ["Cricket", "Hockey", "Football"],
        "answer": "Hockey"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz_page():
    if request.method == "POST":
        score = 0
        for i, q in enumerate(quiz):
            user_answer = request.form.get(f"q{i}")
            if user_answer == q["answer"]:
                score += 1
        return render_template("result.html", score=score, total=len(quiz))
    return render_template("quiz.html", quiz=quiz)

if __name__ == "__main__":
    app.run(debug=True)



