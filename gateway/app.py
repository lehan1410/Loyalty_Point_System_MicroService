
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import requests, os, sys, pathlib

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from shared.config import Config

app = Flask(__name__, template_folder="../frontend/templates", static_folder="../frontend/static")
CORS(app, resources={r"/*": {"origins": "*"}})

@app.after_request
def add_cache_headers(resp):
    if request.path.startswith("/static/"):
        resp.headers["Cache-Control"] = "public, max-age=604800"
    return resp

@app.route("/health")
def health():
    return {"ok": True, "service": "gateway", "domain": Config.GATEWAY_DOMAIN}

@app.route("/")
def root():
    return render_template("login.html")

@app.route("/mall")
def mall_page():
    return render_template("mall.html")

@app.route("/brand")
def brand_page():
    return render_template("brand.html")

@app.route("/customer")
def customer_page():
    return render_template("customer.html")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/forgot_password")
def forgot_password_page():
    return render_template("forgot_password.html")

@app.route("/reset_password")
def reset_password_page():
    return render_template("reset_password.html")

@app.route("/campaign/create_campaign")
def create_campaign_page():
    return render_template("create_campaign.html")

@app.route("/voucher/voucher")
def create_voucher_page():
    return render_template("create_voucher.html")

@app.route("/ad/create")
def create_ad_page():
    return render_template("create_ad.html")

@app.route("/user/transaction_qr")
def transaction_qr_page():
    return render_template("transaction_qr.html")

SERVICES = {
    "user": os.getenv("USER_SERVICE_URL", "https://user-service.onrender.com"),
    "notification": os.getenv("NOTIFICATION_SERVICE_URL", "https://notification-service.onrender.com"),
    "brand": os.getenv("BRAND_SERVICE_URL", "https://brand-service.onrender.com"),
    "campaign": os.getenv("CAMPAIGN_SERVICE_URL", "https://campaign-service.onrender.com"),
    "point": os.getenv("POINT_SERVICE_URL", "https://point-service.onrender.com"),
    "voucher": os.getenv("VOUCHER_SERVICE_URL", "https://voucher-service.onrender.com"),
    "ad": os.getenv("AD_SERVICE_URL", "https://advertising-service.onrender.com"),
}

@app.route("/api/<service>/<path:endpoint>", methods=["GET","POST","PUT","PATCH","DELETE"])
def proxy(service, endpoint):
    base = SERVICES.get(service)
    if not base:
        return jsonify({"success": False, "error": f"Unknown service '{service}'"}), 400
    url = f"{base.rstrip('/')}/{endpoint.lstrip('/')}"
    method = request.method
    out_json = request.get_json(silent=True) if request.is_json else None
    out_data = None if out_json is not None else (request.form.to_dict(flat=True) if request.form else None)
    headers = {"Content-Type": "application/json"} if out_json is not None else {}
    try:
        resp = requests.request(method, url, params=request.args, json=out_json, data=out_data, headers=headers, timeout=12)
        return (resp.text, resp.status_code, resp.headers.items())
    except requests.RequestException as e:
        return jsonify({"success": False, "error": str(e), "target": url}), 502
