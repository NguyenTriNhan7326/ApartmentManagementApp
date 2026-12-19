from flask import render_template
from eapp import app

@app.route('/')
def index():
    type = ['1PN', '2PN', 'Duplex', 'Studio']

    return render_template('index.html', type=type)

if __name__=='__main__':
    app.run(debug=True)