# ============================================================
#  MAIN ENTRY POINT
#  Runs the Flask application
# ============================================================

from app import app

if __name__ == "__main__":
    # print("\n🔥 Robo Vision Dashboard Starting...")
    # print("📡 Visit http://127.0.0.1:5000 or your LAN IP\n")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=True
    )