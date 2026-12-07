import os
import json
from flask import Flask, jsonify, redirect, request
from google_auth_oauthlib.flow import Flow

app = Flask(__name__)

CLIENT_ID = os.environ.get("YOUTUBE_CLIENT_ID")
CLIENT_SECRET = os.environ.get("YOUTUBE_CLIENT_SECRET")

REDIRECT_URI = (
    "https://meegodvariabbaisurya-automation.onrender.com/oauth2callback"
)

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


@app.route("/")
def home():
    return jsonify({
        "project": "Meegodvariabbaisurya",
        "status": "backend running"
    })


@app.route("/health")
def health():
    return jsonify({"ok": True})


@app.route("/auth/youtube")
def youtube_auth():
    if not CLIENT_ID or not CLIENT_SECRET:
        return jsonify({"error": "YouTube OAuth credentials not configured"}), 500

    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token"
            }
        },
        scopes=SCOPES
    )

    flow.redirect_uri = REDIRECT_URI

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent"
    )

    return redirect(authorization_url)


@app.route("/oauth2callback")
def oauth2callback():
    if not CLIENT_ID or not CLIENT_SECRET:
        return jsonify({"error": "OAuth credentials not configured"}), 500

    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token"
            }
        },
        scopes=SCOPES
    )

    flow.redirect_uri = REDIRECT_URI
    flow.fetch_token(authorization_response=request.url)

    credentials = flow.credentials

    with open("youtube_token.json", "w") as token_file:
        token_file.write(credentials.to_json())

    return "YouTube authorization successful!"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
