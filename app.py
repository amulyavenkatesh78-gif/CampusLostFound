from flask import Flask, render_template, request, redirect
import sqlite3
app = Flask(__name__)


@app.route("/")
def home():

    search = request.args.get("search", "").strip()

    connection = sqlite3.connect("lost_found.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    if search:

        cursor.execute("""
            SELECT * FROM items
            WHERE item_name LIKE ?
               OR category LIKE ?
               OR description LIKE ?
               OR location LIKE ?
            ORDER BY id DESC
        """, (
            f"%{search}%",
            f"%{search}%",
            f"%{search}%",
            f"%{search}%"
        ))

    else:

        cursor.execute("""
            SELECT * FROM items
            ORDER BY id DESC
        """)

    items = cursor.fetchall()

    connection.close()

    return render_template(
        "index.html",
        items=items,
        search=search
    )
@app.route("/report-lost", methods=["GET", "POST"])
def report_lost():

    if request.method == "POST":

        item_name = request.form["item_name"]
        category = request.form["category"]
        description = request.form["description"]
        location = request.form["location"]
        date_lost = request.form["date_lost"]
        contact = request.form["contact"]

        connection = sqlite3.connect("lost_found.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO items
            (item_name, category, description, location, date_lost, contact)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            item_name,
            category,
            description,
            location,
            date_lost,
            contact
        ))

        connection.commit()
        connection.close()

        return "Lost item reported successfully!"

    return render_template("report_lost.html")

@app.route("/report-found", methods=["GET", "POST"])
def report_found():

    if request.method == "POST":

        item_name = request.form["item_name"]
        category = request.form["category"]
        description = request.form["description"]
        location = request.form["location"]
        date_found = request.form["date_found"]
        contact = request.form["contact"]

        connection = sqlite3.connect("lost_found.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO items
            (item_name, category, description, location, date_lost, contact, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            item_name,
            category,
            description,
            location,
            date_found,
            contact,
            "Found"
        ))

        connection.commit()
        connection.close()

        return "Found item reported successfully!"

    return render_template("report_found.html")

@app.route("/mark-returned/<int:item_id>", methods=["POST"])
def mark_returned(item_id):

    connection = sqlite3.connect("lost_found.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE items
        SET status = ?
        WHERE id = ?
    """, ("Returned", item_id))

    connection.commit()
    connection.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)