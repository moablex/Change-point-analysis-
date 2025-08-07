from flask import Blueprint, jsonify
import pandas as pd
from utils.data_loader import load_price_data, load_event_data

api_bp = Blueprint('api', __name__)

@api_bp.route('/api/prices')
def get_prices():
    df = load_price_data()
    return df.to_json(orient='records')

@api_bp.route('/api/events')
def get_events():
    df = load_event_data()
    return df.to_json(orient='records')