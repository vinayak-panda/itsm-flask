from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey"


# ---------- DATABASE CONNECTION ----------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# ---------- HOME ----------
@app.route("/")
def home():
    return redirect("/login")


# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        ).fetchone()
        conn.close()

        if user:
            session["user"] = user["name"]
            return redirect("/dashboard")
        else:
            return "Invalid Credentials"

    return render_template("login.html")


# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    return render_template("dashboard.html", user=session["user"])


# ---------- ADD ASSET ----------
@app.route("/add_asset", methods=["GET", "POST"])
def add_asset():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":
        name = request.form["name"]
        category = request.form["category"]
        serial = request.form["serial"]
        purchase = request.form["purchase"]
        warranty = request.form["warranty"]

        conn = get_db()
        conn.execute(
            "INSERT INTO assets (name, category, serial_number, purchase_date, warranty_expiry) VALUES (?, ?, ?, ?, ?)",
            (name, category, serial, purchase, warranty)
        )
        conn.commit()
        conn.close()

        return redirect("/view_assets")

    return render_template("add_asset.html")


# ---------- VIEW ASSETS ----------
@app.route("/view_assets")
def view_assets():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    assets = conn.execute("SELECT * FROM assets").fetchall()
    conn.close()

    return render_template("view_assets.html", assets=assets)


# ---------- ALLOCATE ASSET ----------
@app.route("/allocate_asset", methods=["GET", "POST"])
def allocate_asset():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()

    if request.method == "POST":
        asset_id = request.form["asset_id"]
        user_id = request.form["user_id"]
        date = request.form["date"]

        # Insert allocation record
        conn.execute(
            "INSERT INTO allocation (asset_id, user_id, allocation_date) VALUES (?, ?, ?)",
            (asset_id, user_id, date)
        )

        # Update asset status
        conn.execute(
            "UPDATE assets SET status='Allocated' WHERE id=?",
            (asset_id,)
        )

        conn.commit()
        conn.close()

        return redirect("/view_assets")

    # Show only available assets
    assets = conn.execute(
        "SELECT * FROM assets WHERE status='Available'"
    ).fetchall()

    # Get employees
    users = conn.execute(
        "SELECT * FROM users WHERE role='Employee'"
    ).fetchall()

    conn.close()

    return render_template("allocate_asset.html", assets=assets, users=users)

@app.route("/allocation_history")
def allocation_history():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()

    records = conn.execute("""
        SELECT allocation.id,
               assets.name AS asset_name,
               users.name AS user_name,
               allocation.allocation_date,
               allocation.return_date
        FROM allocation
        JOIN assets ON allocation.asset_id = assets.id
        JOIN users ON allocation.user_id = users.id
        ORDER BY allocation.id DESC
    """).fetchall()

    conn.close()

    return render_template("allocation_history.html", records=records)


# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")



# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)