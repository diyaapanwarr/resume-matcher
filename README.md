# Resume Matcher (Flask API) - Diya Panwar

Simple Resume Matcher backend that uses TF-IDF + cosine similarity to score how well a resume matches a job description.

## Endpoints
- `GET /` — health check
- `POST /match` — accepts JSON with `job_description` and `resume_text`, returns a match score (0-100)

### Example request
```bash
curl -X POST https://<your-deployed-url>/match \
  -H "Content-Type: application/json" \
  -d '{"job_description":"Backend developer with Python and Django","resume_text":"Experienced in Python, Django, REST APIs"}'
```

### Run locally
```bash
python3 -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Deploy
Deploy to Render/Railway/Vercel (choose Python web service). Use:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

## Notes
- This is a lightweight demo using TF-IDF. For production-grade matching, consider more advanced NLP models or semantic embeddings (SentenceTransformers, OpenAI embeddings).
