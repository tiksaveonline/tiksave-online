import os, re, json, urllib.request, urllib.parse
from flask import Flask, request, jsonify
app = Flask(__name__)
@app.after_request
def cors(r):
    r.headers['Access-Control-Allow-Origin'] = '*'
    r.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return r
@app.get('/')
def home():
    return jsonify(service='TikSave Online API', status='ok', endpoints=['/health','/api/preview?url='])
@app.get('/health')
def health():
    return jsonify(status='ok')
@app.get('/api/preview')
def preview():
    url = request.args.get('url','').strip()
    if 'tiktok.com' not in url:
        return jsonify(error='Please paste a valid TikTok link.'), 400
    api = 'https://www.tiktok.com/oembed?url=' + urllib.parse.quote(url, safe='')
    try:
        req = urllib.request.Request(api, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
        return jsonify(title=data.get('title'), author=data.get('author_name'), thumbnail=data.get('thumbnail_url'), html=data.get('html'), open_url=url, save_steps=['Open the video in TikTok','Tap Share','Tap Save video'])
    except Exception:
        return jsonify(error='Preview not available for this link.', open_url=url), 502
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))
