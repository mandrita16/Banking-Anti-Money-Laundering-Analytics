
from flask import Blueprint, render_template, jsonify


main = Blueprint("main", __name__)


@main.route("/")
def home():

    return render_template("index.html")


@main.route("/health")
def health():

    return jsonify({
        "status": "success",
        "application": "Banking AML Analytics",
        "message": "Application is running"
    })
