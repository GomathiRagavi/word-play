from flask import Flask, render_template, request, redirect, url_for, session
from game_logic import ai_choose_word, validate_user_word, used_words

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Change for production

# ----------------------------
# Routes
# ----------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username").strip()
        if username:
            session["username"] = username
            return redirect(url_for("game"))
        else:
            return render_template("login.html", message="Enter a username")
    return render_template("login.html")


@app.route("/game", methods=["GET", "POST"])
def game():
    if "username" not in session:
        return redirect(url_for("login"))

    username = session["username"]

    # Initialize session variables
    if "conversation" not in session:
        session["conversation"] = []
        session["score"] = 0
        session["expected_letter"] = ""
        used_words.clear()
        # AI starts the game with a word
        first_word = ai_choose_word("a")
        if first_word:
            session["conversation"].append({"speaker": "AI", "word": first_word})
            session["expected_letter"] = first_word[-1]

    message = ""
    game_over = False

    if request.method == "POST":
        if "end_game" in request.form:
            session.pop("conversation", None)
            session.pop("score", None)
            session.pop("expected_letter", None)
            used_words.clear()
            return redirect(url_for("login"))

        user_word = request.form.get("word", "").lower().strip()
        expected_letter = session.get("expected_letter", "")

        valid, msg = validate_user_word(user_word, expected_letter)

        if not valid:
            game_over = True
            message = f"OOPS YOU LOSE!!😭 {msg}"
        else:
            # Valid user word
            session["conversation"].append({"speaker": username, "word": user_word})
            session["score"] += 1
            session["expected_letter"] = user_word[-1]

            # AI turn
            ai_word = ai_choose_word(session["expected_letter"])
            if ai_word is None:
                game_over = True
                message = "🎉 AI failed! YOU WIN! "
            else:
                session["conversation"].append({"speaker": "AI", "word": ai_word})
                session["expected_letter"] = ai_word[-1]

    return render_template(
        "game.html",
        username=username,
        conversation=session["conversation"],
        score=session["score"],
        expected_letter=session["expected_letter"],
        game_over=game_over,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)