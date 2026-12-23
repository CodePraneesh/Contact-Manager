from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary contact storage
contacts = []

# Home page and search
@app.route("/")
def home():
    search = request.args.get("search", "").strip().lower()

    if search:
        filtered_contacts = [
            contact for contact in contacts
            if search in contact["name"].lower()
            or search in contact["phone"].lower()
            or search in contact["email"].lower()
        ]
    else:
        filtered_contacts = contacts

    return render_template(
        "index.html",
        contacts=filtered_contacts,
        search=search
    )


# Add contact
@app.route("/add", methods=["POST"])
def add_contact():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    email = request.form.get("email", "").strip()

    if name and phone and email:
        new_contact = {
            "id": max(
                (contact["id"] for contact in contacts),
                default=0
            ) + 1,
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(new_contact)

    return redirect(url_for("home"))


# Delete contact
@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete_contact(contact_id):
    global contacts

    contacts = [
        contact for contact in contacts
        if contact["id"] != contact_id
    ]

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)