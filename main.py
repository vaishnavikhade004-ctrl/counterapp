from flask import Flask,render_template,request
# app=Flask("__name__,template_folder=htmlpages")

app = Flask(__name__, template_folder="htmlpages")

counter = 0

@app.route('/')
def index():
    return render_template('counter.html',count = counter)


@app.route('/inc')
def inc():
    global counter
    counter +=1
    return render_template('counter.html',count = counter)


@app.route ('/dec')
def dec():
    global counter
    counter -=1
    return render_template('counter.html',count= counter)

@app.route ('/reset')
def reset():
    global counter
    counter = 0
    return render_template('counter.html',count= counter)

if __name__ == '__main__':
    app.run(host='127.0.0.1',port=8000,debug=True)
