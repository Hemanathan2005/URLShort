from flask import Flask, request, redirect, jsonify
from models import URLMap
from database import SessionLocal
from shortener import generate_short_code

app = Flask(__name__)

@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.json
    original_url = data.get("url")
    db = SessionLocal()

    # Generate unique short code
    short_code = generate_short_code()
    while db.query(URLMap).filter_by(short_code=short_code).first():
        short_code = generate_short_code()

    # Save to DB
    url_map = URLMap(original_url=original_url, short_code=short_code)
    db.add(url_map)
    db.commit()
    db.close()

    return jsonify({"short_url": f"http://localhost:5000/{short_code}"})


@app.route('/<short_code>')
def redirect_url(short_code):
    db = SessionLocal()
    url_map = db.query(URLMap).filter_by(short_code=short_code).first()
    db.close()
    if url_map:
        return redirect(url_map.original_url)
    return "URL not found", 404

if __name__ == '__main__':
    app.run(debug=True)
