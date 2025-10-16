from flask import Flask,session,redirect
from authlib.integrations.flask_client import OAuth


app = Flask(_name_)
app.secret_key = "qelmfeognmgeogn"
oauth = OAuth(app)
cid = "LQevpyhuyk1iqkltwaTUbGyFpJVLMaHR"
csec = "rEMA2CouopSW3vRKidZk8rsCupV-SFf4nRcwKG2aO70aUUHFn92BET2EQSrfcHnN"
cdom = "dev-vhtlni7ubp0lkm10.us.auth0.com"
cb = "http://localhost:5000/callback"

auth0 = oauth.register(
    "auth0",
    client_id = cid,
    client_secret = csec,
    client_kwargs = {"scope":"openid profile email"},
    server_metadata_url = f"https://{cdom}/.well-known/openid-configuration"
)


@app.route("/")
def home():
    u = session.get("u")
    if u:
        return f"<h1> Welcome {u['name']}<a href = '/out'>Logout</a></h1>"
    return "<h1>Welcome Guest <a href = '/in'>Login</a></h1>"
@app.route("/in")
def login():
    return oauth.auth0.authorize_redirect(redirect_uri=cb)

@app.route("/callback")
def callback():
    t = auth0.authorize_access_token()
    session["u"] = t["userinfo"]
    return redirect("/")

@app.route("/out")
def out():
    session.clear()
    return redirect("/")


if _name_ == "_main_":
    app.run(debug=True)