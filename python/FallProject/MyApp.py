from flask import Flask, render_template

app = Flask(__name__)

reportCard = [
    {
        "name": "ethical",
        "grade": "B+",
        

    },
    {
        "name": "legal;",
        "grade": "A-",
    
    },
    {
        "name": "economics",
        "grade": "A+",
     
    },
    {
        "name": "philantrhopic",
         "grade": "B+",
         
    }
]




@app.route('/')
def Index():
    return render_template("index.html", pillars = reportCard)

@app.route('/ethical')
def ethical():
    for pillar in reportCard:
        if pillar["name"] == "ethical":
            return render_template("ethical.html", pillar = pillar)
    

@app.route('/economic')
def economic():
    return render_template("economic.html")

@app.route('/legal')
def legal():
    return render_template("legal.html")

@app.route('/philanthropy')
def philanthropy():
    return render_template("philanthropy.html")

if __name__ == '__main__':
    app.run(debug = True)
