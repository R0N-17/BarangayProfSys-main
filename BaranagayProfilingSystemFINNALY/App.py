from flask import Flask, request, redirect, flash
from Controls.BaseControl import BaseController
from Controls.BarangayProfileBE import user_bp

app = Flask(
    __name__,
    template_folder="Design",
    static_folder="static"
)
app.secret_key = "your_secret_key_here"

base = BaseController()

app.register_blueprint(user_bp)


@app.route("/", methods=["GET", "POST"])
def login():
    if base.is_logged_in():
        return redirect("/user/dashboard")

    signup = request.args.get("signup", "0") == "1"

    if request.method == "POST":
        if signup:
            return base.handle_signup()
        else:
            return base.handle_login()

    return base.render("Login.html", signup=signup)


@app.route("/logout")
def logout():
    base.logout_user()
    flash("Logged out successfully.", "success")
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
