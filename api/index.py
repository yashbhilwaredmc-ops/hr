from app import app as vercel_app

# Vercel Python functions expect a WSGI app object named 'app'
app = vercel_app
