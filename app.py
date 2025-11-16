from flask import Flask, request, jsonify
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return jsonify({"status": "Resume Matcher running"})

@app.route("/match", methods=["POST"])
def match():
    '''
    Expects JSON:
    {
        "job_description": "...",
        "resume_text": "..."
    }
    Returns:
    {"score": float (0-100)}
    '''
    data = request.get_json(force=True, silent=True)
    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400
    jd = data.get("job_description", "") or data.get("jd", "")
    resume = data.get("resume_text", "") or data.get("resume", "")
    if not jd or not resume:
        return jsonify({"error": "Provide both 'job_description' and 'resume_text' in the JSON body"}), 400

    try:
        corpus = [jd, resume]
        vect = TfidfVectorizer().fit_transform(corpus)
        vecs = vect.toarray()
        score = float(cosine_similarity([vecs[0]], [vecs[1]])[0][0])
        return jsonify({"score": round(score * 100, 2)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
