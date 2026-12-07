# Meegodvariabbaisurya automation — starter backend

This is only a safe starter service. It does **not** yet generate videos or publish to YouTube, Instagram, or Facebook.

## Files
- `app.py`: Flask web service with `/` and `/health` endpoints.
- `Dockerfile`: container build instructions for Cloud Run.
- `requirements.txt`: Python dependencies.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```
Open `http://localhost:8080/health`.

## Before production publishing
The service still needs:
1. A deployed HTTPS URL and secure secret storage.
2. YouTube OAuth consent configuration, an OAuth client with the correct redirect URI, and upload code.
3. Meta app setup, Instagram professional-account permissions, Page permissions, and publishing implementation.
4. Video generation/storage, rights-cleared audio and visuals, captions/subtitles, and thumbnail creation.
5. A scheduler, retry handling, logging, and safeguards against duplicate posts.

Do not commit passwords, OAuth client secrets, access tokens, or API keys. Use Cloud Run Secret Manager or another secure secret store. YouTube API uploads may be subject to quota and verification/restrictions; Meta publishing also requires permissions and eligible account setup.
