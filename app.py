from flask import Flask, render_template, request, redirect, url_for, flash

import database

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"


@app.route("/")
def index():
    search = request.args.get("q", "").strip()
    items = database.get_all_items(search=search or None)
    summary = database.get_summary()
    return render_template("index.html", items=items, summary=summary, search=search)


@app.route("/items/new", methods=["GET", "POST"])
def new_item():
    if request.method == "POST":
        try:
            database.add_item(
                name=request.form["name"].strip(),
                sku=request.form["sku"].strip(),
                category=request.form.get("category", "General").strip() or "General",
                quantity=int(request.form.get("quantity", 0)),
                price=float(request.form.get("price", 0.0)),
            )
            flash(f"Added \"{request.form['name']}\" to inventory.", "success")
            return redirect(url_for("index"))
        except Exception as exc:
            flash(f"Could not add item: {exc}", "error")
    return render_template("form.html", item=None, action="Add")


@app.route("/items/<int:item_id>/edit", methods=["GET", "POST"])
def edit_item(item_id):
    item = database.get_item(item_id)
    if item is None:
        flash("Item not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        try:
            database.update_item(
                item_id=item_id,
                name=request.form["name"].strip(),
                sku=request.form["sku"].strip(),
                category=request.form.get("category", "General").strip() or "General",
                quantity=int(request.form.get("quantity", 0)),
                price=float(request.form.get("price", 0.0)),
            )
            flash(f"Updated \"{request.form['name']}\".", "success")
            return redirect(url_for("index"))
        except Exception as exc:
            flash(f"Could not update item: {exc}", "error")
    return render_template("form.html", item=item, action="Edit")


@app.route("/items/<int:item_id>/delete", methods=["POST"])
def delete_item(item_id):
    item = database.get_item(item_id)
    if item is not None:
        database.delete_item(item_id)
        flash(f"Deleted \"{item['name']}\".", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    database.init_db()
    app.run(debug=True)
