
from flask import Flask, render_template, request, jsonify
from pypdf import PdfReader
import os

from resume_analyzer import analyze_resume


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================================
# HOME
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# RESUME UPLOAD
# ==========================================

@app.route("/analyze", methods=["POST"])
def analyze():

    try:

        if "resume" not in request.files:

            return jsonify({
                "success": False,
                "error": "No resume uploaded."
            }), 400


        file = request.files["resume"]


        if file.filename == "":

            return jsonify({
                "success": False,
                "error": "Please select a resume."
            }), 400


        if not file.filename.lower().endswith(".pdf"):

            return jsonify({
                "success": False,
                "error": "Only PDF files are supported."
            }), 400


        # Save PDF
        file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(file_path)


        # ==================================
        # EXTRACT PDF TEXT
        # ==================================

        reader = PdfReader(file_path)

        text = ""


        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"


        if not text.strip():

            return jsonify({
                "success": False,
                "error": "Could not extract text from the PDF."
            }), 400


        # ==================================
        # ANALYZE RESUME
        # ==================================

        result = analyze_resume(text)


        return jsonify({

            "success": True,

            "filename": file.filename,

            "score": result["score"],

            "skills": result["skills"],

            "experience": result["experience"],

            "education": result["education"],

            "projects": result["projects"],

            "strengths": result["strengths"],

            "weaknesses": result["weaknesses"],

            "recommendations": result["recommendations"]

        })


    except Exception as error:

        print("ERROR:", error)

        return jsonify({

            "success": False,

            "error": str(error)

        }), 500


# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )