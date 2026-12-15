import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

GEMINI_KEY = os.environ.get("GEMINI_KEY", "")
TAVILY_KEY = os.environ.get("TAVILY_KEY", "")

@app.route("/")
def home():
    return "APEX API Chal Rahi Hai ✅"

@app.route("/ask")
def ask():
    q = request.args.get("q", "")
    low = q.lower()

    # SIRF APEX WALA OFFLINE SIR - BAAKI SAB GOOGLE WALA SIR
    if "dca" in low or "pgdca" in low or "tally" in low or "hardware" in low or "fee" in low or "course" in low:
        return jsonify({"answer": "APEX Course ke liye Call karo - 9776362047. DCA 5999, PGDCA 9999, Tally 4999, Hardware 6999."})

    # 1. TAVILY - GOOGLE JAISA SEARCH SIR
    netInfo = ""
    tavilyAns = ""
    try:
        s = requests.post("https://api.tavily.com/search", json={"api_key": TAVILY_KEY, "query": q, "max_results": 5, "include_answer": True, "search_depth": "advanced"}, timeout=15)
        sdata = s.json()
        tavilyAns = sdata.get("answer", "")
        netInfo = tavilyAns or " ".join([r.get("content","") for r in sdata.get("results",[])])[:3000]
        print("TAVILY:", tavilyAns[:200])
    except Exception as e:
        print("TAVILY FAIL:", e)

    # 2. GEMINI - GOOGLE AI SIR
    try:
        g = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_KEY}",
            json={"contents":[{"parts":[{"text": f"You are a helpful assistant. Use this Google search info: {netInfo} Question: {q} Give short, correct answer in simple English/Hinglish. If question asks name, give name directly."}]}]}, timeout=20)
        gdata = g.json()
        ans = gdata["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"answer": ans})
    except Exception as e:
        print("GEMINI FAIL:", e)

    # 3. AGAR GEMINI FAIL - TO TAVILY KA ANSWER HI DE DO SIR - GOOGLE WALA SIR
    if tavilyAns:
        return jsonify({"answer": tavilyAns})
    if netInfo:
        return jsonify({"answer": netInfo[:600]})

    return jsonify({"answer": "Google se nahi mila Sir - Call karo - 9776362047."})

if __name__ == "__main__":
    app.run(port=10000)
