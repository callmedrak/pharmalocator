from app import app, init_db

# Initialise the database (creates tables + admin account) before
# Gunicorn starts serving requests.
init_db()

if __name__ == "__main__":
    app.run()
