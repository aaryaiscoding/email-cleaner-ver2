from flask import Flask,redirect,request
from google_auth_oauthlib.flow import Flow
app= Flask(__name__)
@app.route("/login")
def login():
    flow=Flow.from_client_secrets_file(
        "client_secrets.json", 
        scopes=['http://www.googleapis.com/auth/gmail.modify'],
        redirect_uri="http://localhost:8080/callback"
    )
    auth_url,_=flow.authorization_url(prompt='consent')
    return redirect(auth_url)
@app.route("/callback")
def callback():
    flow= Flow.from_client_secrets_file("client_secrets.json",
    scopes=['http://www.googleapis.com/auth/gmail.modify'],
    redirect_uri="http://localhost:8080/callback"
    )
    flow.fetch_token(authorization_response=request.url)
    credentials=flow.credentials
    with open('credential.json','w') as token:
        token.write(credentials.to_json())
    return "Login successful"

if __name__=="__main__":
    app.run(port=8080, debug=True)