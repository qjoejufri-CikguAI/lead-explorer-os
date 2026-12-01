from flask import Flask, jsonify
from flask_cors import CORS
from supabase import create_client, Client
import threading
import time
import random
from datetime import datetime

app = Flask(__name__)
CORS(app) # Benarkan HTML Vercel abg call server ni

# --- SETUP SUPABASE ---
SUPABASE_URL = "https://ypcccthqbnkurkslsvdi.supabase.co"
SUPABASE_KEY = "sb_publishable_psEsjDPRCqYEencypzNW9g_NgRW7ZPj"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Flag untuk kawal hunter berjalan atau stop
hunter_running = False
hunter_thread = None

# --- SIMULASI SCRAPER ---
def scrape_coway_tiktok():
    global hunter_running
    print("Hunter Coway dimulakan... Mencari leads penapis air...")
    
    while hunter_running:
        try:
            # SIMULASI: Kita reka data macam baru jumpa dari TikTok Live
            data_leads = {
                "nama": f"User_{random.randint(100, 999)}",
                "niche": "Penapis Air",
                "kawasan": random.choice(["Shah Alam", "Kuala Lumpur", "Johor Bahru", "Penang"]),
                "live_dari": "TikTok Live",
                "konteks": random.choice(["Tanya harga coway berapa", "Nak tau promosi bulan ni", "Tanya pasal filter air", "Coway ok tak?"]),
                "skor_niat": round(random.uniform(0.6, 0.99), 1),
                "taraf": random.choice(["Super Hot", "Hot", "Warm"]),
                "tarikh": datetime.now().strftime("%d/%m/%Y, %H:%M:%S"),
                "profil_link": f"https://tiktok.com/@{random.randint(10000, 99999)}",
                "status_dm": False
            }

            # Masukkan ke Supabase
            response = supabase.table("coway_leads").insert(data_leads).execute()
            print(f"[+] Berjaya masukkan: {data_leads['nama']} - {data_leads['konteks']}")
            
            # Tunggu 5 saat sebelum cari lead baru (untuk elak block)
            time.sleep(5)
            
        except Exception as e:
            print(f"[-] Error: {e}")
            time.sleep(5)

# --- API ENDPOINTS ---
@app.route('/start-coway', methods=['POST'])
def start_hunter():
    global hunter_running, hunter_thread
    if not hunter_running:
        hunter_running = True
        hunter_thread = threading.Thread(target=scrape_coway_tiktok)
        hunter_thread.start()
        return jsonify({"status": "success", "message": "Hunter Coway dihidupkan."})
    return jsonify({"status": "info", "message": "Hunter dah berjalan."})

@app.route('/stop', methods=['POST'])
def stop_hunter():
    global hunter_running
    hunter_running = False
    return jsonify({"status": "success", "message": "Hunter dihentikan."})

if __name__ == '__main__':
    print("Server Coway Hunter sedia di port 8001")
    # Kita guna port 8001 supaya tak clash dengan tiktok_hunter.py abg (yang mungkin guna port 8000)
    app.run(port=8001, debug=True, use_reloader=False)