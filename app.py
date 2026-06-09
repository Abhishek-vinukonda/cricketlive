from flask import Flask, render_template

app = Flask(__name__)

matches =[
    {"id":1,"team1":"RCB","team2":"SRH","score":"180/4","status":"Live"},
    {"id":2,"team1":"KKR","team2":"DC","score":"154/3","status":"Completed"},
    {"id":3,"team1":"CSK","team2":"MI","score":"N/A","Status":"Upcoming"},
    {"id":4,"team1":"India","team2":"Australia","Score":"N/A","Status":"Upcoming"}
]

@app.route("/")
def home():
    return render_template("index.html",matches=matches)

@app.route("/match/<int:id>")
def match(id):
    selected_match = None

    for m in matches:
        if m["id"] == id:
            selected_match = m 

    return render_template("match.html",match = selected_match)
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ =="__main__":
    app.run(debug=True)