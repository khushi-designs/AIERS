from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# Replace or expand these sample answers with verified college information.
KNOWLEDGE_BASE = {
    "admission": {
        "keywords": ["admission", "apply", "application", "eligibility", "counselling", "documents"],
        "answer": "For admission enquiries, ask about eligibility, application steps, required documents and counselling. Please confirm current dates and eligibility with the official IIST admission office."
    },
    "fees": {
        "keywords": ["fee", "fees", "payment", "scholarship", "installment", "refund", "tuition"],
        "answer": "For fees and scholarships, the accounts office can confirm the latest course-wise fee structure, payment schedule, scholarship options and refund rules."
    },
    "academics": {
        "keywords": ["academic", "course", "branch", "syllabus", "subject", "class", "department", "btech"],
        "answer": "I can help with courses, branches, subjects, syllabus and departments. Tell me your branch and semester to narrow down your academic query."
    },
    "exams": {
        "keywords": ["exam", "examination", "timetable", "result", "internal", "practical", "test", "schedule", "admit card"],
        "answer": "For exam-related help, you can ask about examination schedules, internal assessments, practicals, results and admit cards. Check official college or university notices for confirmed dates."
    },
    "hostel": {
        "keywords": ["hostel", "room", "mess", "food", "warden", "accommodation"],
        "answer": "For hostel enquiries, ask about accommodation, room allocation, mess facilities, hostel fees and rules. Availability and current charges should be confirmed with the hostel office."
    },
    "transport": {
        "keywords": ["transport", "bus", "route", "pickup", "drop", "vehicle"],
        "answer": "For transport enquiries, ask about bus routes, pickup and drop points, timings and transport fees. Please confirm the latest details with the transport office."
    },
    "faculty": {
        "keywords": ["faculty", "teacher", "professor", "hod", "staff", "department head"],
        "answer": "I can help with faculty and department enquiries. Mention the department or subject you are interested in."
    },
    "rules": {
        "keywords": ["rule", "rules", "policy", "attendance", "discipline", "uniform", "leave", "permission", "holiday"],
        "answer": "You can ask about attendance, discipline, leave and campus guidelines. For official policies, refer to the latest college notices or contact the administration."
    },
    "greeting": {
        "keywords": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
        "answer": "Hello! 👋 Welcome to AIERS. I'm your virtual campus assistant. Ask me about academics, admissions, fees, exams, hostel, transport, faculty or college rules."
    }
}

def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def get_answer(message):
    cleaned = " ".join(words(message))
    if not cleaned:
        return "Please type a question and I'll do my best to help."

    best_category, best_score = None, 0
    for category, data in KNOWLEDGE_BASE.items():
        score = 0
        for keyword in data["keywords"]:
            kw = " ".join(words(keyword))
            if kw and kw in cleaned:
                score += len(kw.split()) + 1
        if score > best_score:
            best_category, best_score = category, score

    if best_category and best_score:
        return KNOWLEDGE_BASE[best_category]["answer"]

    return ("I couldn't match that question to my current college information. "
            "Try asking about admissions, fees, academics, exams, hostel, transport, faculty or college rules.")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    if not message:
        return jsonify({"reply": "Please enter a message."}), 400
    return jsonify({"reply": get_answer(message)})

if __name__ == "__main__":
    app.run(debug=True)
