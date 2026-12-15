from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

GEMINI_KEY = "YAHAN APKI GEMINI KEY DALO"
TAVILY_KEY = "YAHAN APKI TAVILY KEY DALO"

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

@app.route("/ask")
@app.route("/chat")
def ask():
    q = request.args.get("q", "")
    low = q.lower()

    # 1. PEHLE BAAT-CHEET WALE
    if "your name" in low or "who are you" in low:
        return jsonify({"answer": "I am APEX Assistant! Main APEX Computer Education, Bhikagadia ka Digital Assistant hu."})
    if "how are you" in low:
        return jsonify({"answer": "Main bahut badhiya hu! 😊 Aap kaise ho? Aapko kaunsa Course sikhna hai?"})
    if "all course" in low or low.strip() == "courses":
        return jsonify({"answer": "Hamare Courses: DCA 5999, PGDCA 9999, Hardware 6999, Networking 6999, Tally 4999, Typing 2999. Kisi ek ka naam likho!"})

    # 2. PEHLE APEX COURSES
    for key, ans in COURSES.items():
        if key in low:
            return jsonify({"answer": ans})

    # 3. BAAKI SAB - REAL-TIME INTERNET + AI SIR
    try:
        # Internet se Real-Time Search
        s = requests.post("https://api.tavily.com/search", json={"api_key": TAVILY_KEY, "query": q, "max_results": 3, "include_answer": True}, timeout=10)
        sdata = s.json()
        netInfo = sdata.get("answer", "") or " ".join([r.get("content","") for r in sdata.get("results",[])])[:2000]

        # AI se Answer Banao
        g = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_KEY}",
            json={"contents":[{"parts":[{"text": f"You are APEX Assistant, Bhikagadia computer centre helper. Use this real-time internet info: {netInfo} Question: {q} Answer in simple Hinglish, short, easy. If question asks for code, give full code."}]}]}, timeout=20)
        gdata = g.json()
        ans = gdata["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"answer": ans})
    except Exception as e:
        print(e)

    # 4. LAST ME WIKIPEDIA
    try:
        clean = low.replace("what is","").replace("who is","").strip()
        r = requests.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{clean}", timeout=5)
        data = r.json()
        if "extract" in data:
            return jsonify({"answer": data["extract"][:600]})
    except:
        pass

    return jsonify({"answer": "Bahut achha question hai! Detail ke liye Call karo - 9776362047."})

if __name__ == "__main__":
    app.run(port=10000)
