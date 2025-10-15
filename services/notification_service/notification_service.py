
from flask import Flask, request, jsonify, Blueprint
from flask_cors import CORS
import pathlib, sys

BASE_DIR = pathlib.Path(__file__).resolve().parents[2]
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from shared.db_pool import get_db_connection

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})
bp = Blueprint("notification", __name__)
app.register_blueprint(bp, url_prefix="/notification")

@app.route("/health")
def health():
    return {"ok": True, "service": "notification-service"}

@bp.route("/list", methods=["GET"])
def list_items():
    try:
        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM Notification ORDER BY 1 DESC LIMIT 100")
        rows = cur.fetchall()
        cur.close(); conn.close()
        return jsonify({"success": True, "data": rows}), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@bp.route("/create", methods=["POST"])
def create_item():
    try:
        # TODO: Insert to Notification
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        conn.commit()
        cur.close(); conn.close()
        return jsonify({"success": True}), 201
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@bp.route("/update/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        conn.commit()
        cur.close(); conn.close()
        return jsonify({"success": True}), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@bp.route("/delete/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        conn.commit()
        cur.close(); conn.close()
        return jsonify({"success": True}), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
