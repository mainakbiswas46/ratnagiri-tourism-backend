from flask import Blueprint, jsonify
from sqlalchemy import text
from app import db

bp = Blueprint('main', __name__)

@bp.route('/', methods=['GET'])
def index():
    return jsonify({
        "status": "success",
        "message": "Antigravity Flask Backend Initialized Ready for PostGIS"
    }), 200

@bp.route('/api/locations', methods=['GET'])
def get_locations():
    try:
        result = db.session.execute(text("SELECT * FROM locations")).mappings().all()
        return jsonify([dict(row) for row in result]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/api/homestays', methods=['GET'])
def get_homestays():
    try:
        result = db.session.execute(text("SELECT * FROM homestays")).mappings().all()
        return jsonify([dict(row) for row in result]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/api/eco', methods=['GET'])
def get_eco():
    try:
        result = db.session.execute(text("SELECT * FROM eco_and_water")).mappings().all()
        return jsonify([dict(row) for row in result]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
