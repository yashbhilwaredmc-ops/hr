from app import app as flask_app

# Health endpoint for quick 200 checks on Vercel
@flask_app.get("/health")
def _health():
    return {"ok": True}

# Vercel Python functions expect a WSGI app object named 'app'
app = flask_app
