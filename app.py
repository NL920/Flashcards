from flask import Flask, render_template, request, session, redirect, flash, url_for
import fiszki
import random
import os

app = Flask(__name__)

app.secret_key = "fufueyg3221921jdcz74dis8w3rgcjidhxhsi"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/flashcards")
def flashcards():
    return render_template("flashcards.html")

@app.route("/add", methods=["GET", "POST"])
def add():

    message=""

    if request.method == "POST":
        frword = request.form["addfrench"]
        plword = request.form["addpolish"]
        fiszki.dodaj_haslo(plword, frword)
        if frword =="" or plword =="":
            message = "Puste hasło!"
        else:
            message = "Dodano fiszkę!"
    return render_template("add.html", message=message)

@app.route("/delete", methods=["GET", "POST"])


def delete():
    polskie, francuskie = fiszki.wczytaj_slowa()
    francuskie.sort()
    elementy = francuskie
    message=""

    if request.method == "POST":
        frword = request.form["deletefrench"]
        if frword =="":
            message = "Puste usunięcie!"
        else:
            if fiszki.check(frword)==True:
                message = "Usunięto fiszkę!"
            else:
                message = "Hasła nie ma w bazie!"
        fiszki.usun_haslo(frword)
        polskie, francuskie = fiszki.wczytaj_slowa()
        francuskie.sort()
        elementy = francuskie

    return render_template("delete.html", message=message, elementy = elementy)

@app.route("/check",  methods=["GET", "POST"])
def check():

    message=""

    if request.method == "POST":
        frword = request.form["checkword"]
        if frword =="":
            message = "Puste zapytanie!"
        else:
            if fiszki.check(frword)==True:
                message = "Fiszka jest w bazie!"
            else:
                message = "Hasła nie ma w bazie!"

    return render_template("check.html", message=message)

@app.route("/polish",methods=["GET", "POST"])
def polish():
    if not os.path.exists("polishbufor.txt"):
        fiszki.create_buffer("polishbufor.txt")
    response=""
    definicja = ""
    polskie, francuskie = fiszki.wczytaj_buffor("polishbufor.txt")
    if request.method == "GET":
        if len(francuskie) == 0:
            flash("Super! Wszystkie fiszki zostały powtórzone!" , "success")
            os.remove("polishbufor.txt")
        elif len(polskie) > 0:
            position = random.randint(0, len(polskie)-1)
            session["position"] = position
            definicja = polskie[position]  
    elif request.method == "POST":
        position = session.get("position")
        if position is None:
            return redirect("/polish")
        response = request.form["response"]
        if response.lower() == francuskie[position].lower():
            flash("Dobrze!", "success")
            francuskie.pop(position)
            polskie.pop(position)
            fiszki.remove_entry(position,"polishbufor.txt")
            return redirect(url_for("polish"))
        else:   
            flash("Poprawna odpowiedź to:"+str(francuskie[position]), "fail")
            return redirect(url_for("polish"))

    return render_template("polish.html", definicja=definicja, response=response)

@app.route("/french",methods=["GET", "POST"])
def french():
    if not os.path.exists("frenchbufor.txt"):
        fiszki.create_buffer("frenchbufor.txt")
    response=""
    definicja = ""
    polskie, francuskie = fiszki.wczytaj_buffor("frenchbufor.txt")
    if request.method == "GET":
        if len(francuskie) == 0:
            flash("Super! Wszystkie fiszki zostały powtórzone!" , "success")
            os.remove("frenchbufor.txt")
        elif len(polskie) > 0:
            position = random.randint(0, len(polskie)-1)
            session["position"] = position
            definicja = francuskie[position]  
    elif request.method == "POST":
        position = session.get("position")
        if position is None:
            return redirect(url_for("french"))
        response = request.form["response"]
        if response.lower() == polskie[position].lower():
            flash("Dobrze!", "success")
            francuskie.pop(position)
            polskie.pop(position)
            fiszki.remove_entry(position,"frenchbufor.txt")
            return redirect(url_for("french"))
        else:   
            flash("Poprawna odpowiedź to:"+str(polskie[position]), "fail")
            return redirect(url_for("french"))

    return render_template("french.html", definicja=definicja, response=response)


app.run(debug=True)