from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # Website se connect karne ke liye

# APEX KA DATA - Yaha Aap Apne Courses Add Kar Sakte Ho Sir
COURSES = {
    "dca": "DCA - 6 Months, Fees ₹5,999. Word, Excel, Internet, Tally Basic. Beginner ke liye best hai.",
    "pgdca": "PGDCA - 12 Months, Fees ₹9,999. MS Office + Tally + Internet. Job ke liye best hai. Call - 9776362047",
    "adca": "ADCA - 12 Months, Fees ₹11,999. Advanced Diploma - Excel Advanced, Tally, Web Basics.",
    "tally": "Tally + GST - 3 Months, Fees ₹4,999. Accounting, GST, Billing. Job me bahut demand hai.",
    "hardware": "Computer Hardware - 4 Months, Fees ₹6,999. Repair, Assembling, Formatting, Printer, CCTV.",
    "networking": "Networking - 4 Months, Fees ₹6,999. LAN, WiFi, Router, Crimping, IP Setting.",
    "typing": "Typing Odia / English - 3 Months, Fees ₹2,999. Govt Job ke liye speed typing.",
    "excel": "MS Excel Advanced - 2 Months, Fees ₹3,499. VLOOKUP, Pivot Table, PowerPoint.",
    "fees": "Fees - DCA 5999, PGDCA 9999, Hardware 6999, Networking 6999, Tally 4999, Typing 2999.",
    "timing": "Timing - Morning 7-10, Afternoon 12-4, Evening 4-7.",
    "admission": "Admission Open Hai! Aadhar Card leke Centre aao. Free Demo Class milegi. Call - 9776362047",
    "address": "APEX Computer Education, Bhikagadia, Odisha. Call - 9776362047"
}

@app.route("/")
def home():
    return "APEX API Chal Rahi Hai Sir! ✅"

@app.route("/chat")
def chat():
    q = request.args.get("q", "").lower()

    # 1. PEHLE APEX KA ANSWER DHOONDHO
    for key, ans in COURSES.items():
        if key in q:
            return jsonify({"answer": ans})

    if "who are you" in q or "your name" in q:
        return jsonify({"answer": "I am APEX Assistant! Main APEX Computer Education, Bhikagadia ka Digital Assistant hu."})

    if "all course" in q or "courses" in q:
        return jsonify({"answer": "Hamare Courses: DCA 5999, PGDCA 9999, Hardware 6999, Networking 6999, Tally 4999, Typing 2999. Kisi ek ka naam likho!"})

    # 2. AGAR APEX ME NAHI MILA, TO WIKIPEDIA SE LAO - FREE
    try:
        clean = q.replace("what is", "").replace("who is", "").strip()
        r = requests.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{clean}", timeout=5)
        data = r.json()
        if "extract" in data:
            return jsonify({"answer": data["extract"][:500]})
    except:
        pass

    # 3. LAST ME FRIENDLY ANSWER
    return jsonify({"answer": "Bahut achha question hai! Detail ke liye Call karo - 9776362047. Ya DCA / Tally likho, uska answer turant dunga."})

if __name__ == "__main__":
    app.run(port=5000)
