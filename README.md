# Nia Clipping

Nia Clipping is an early MVP for turning a long video into short vertical clips using OpenAI transcription and FFmpeg.

## Included
- Video upload through a simple web page
- Audio extraction and transcription with OpenAI
- AI selection of short moments
- Vertical 9:16 MP4 clip rendering with FFmpeg
- Download links for generated clips

## Important MVP limitations
This is a prototype, not a production-ready SaaS. It does not yet include user accounts, subscriptions, M-Pesa/card payments, permanent cloud storage, background processing, burned-in captions, or an admin dashboard. Render's local disk may be temporary, so generated files can disappear after a restart or redeploy. Keep test videos short.

## Deploy to Render
1. Create a GitHub repository named `nia-clipping`.
2. Upload the extracted contents of this ZIP to the repository root (upload the files and folders, not the ZIP itself).
3. In Render, create **New + → Web Service**, connect the GitHub repository, and select the Docker runtime if prompted.
4. Use these settings:
   - Root Directory: leave blank
   - Dockerfile Path: `Dockerfile`
   - Docker Context Directory: `.`
5. Add an environment variable:
   - Key: `OPENAI_API_KEY`
   - Value: your OpenAI API key (never put it in GitHub or share it in chat)
6. Deploy. When deployment finishes, open `https://YOUR-SERVICE.onrender.com/health`. It should return `{"status":"ok","service":"nia-clipping"}`.

## Run locally
Requires Python 3.11+ and FFmpeg.
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
uvicorn backend.app.main:app --reload
```
Open http://127.0.0.1:8000

## Security and cost
- Never commit API keys.
- OpenAI API usage may incur separate charges.
- The MVP currently has no login or per-user limits. Do not expose it publicly for unrestricted use until authentication, rate limits, storage controls, and abuse protection are added.
