from flask import Flask, render_template, redirect ,url_for, request
app = Flask(__name__, template_folder="templets", static_folder="static")


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/dash')
def dash():
    return render_template('dasboard.html')

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            print(username,password)

            if username == "admin" and password == 'admin':
                 return redirect(url_for('dash'))
            else:
                 return redirect(url_for('login'))
            


    return render_template("login.html")
    

@app.route('/registration', methods = ['GET', 'POST'])
def registration():

    if request.method == 'POST':
            firstname = request.form.get('f_name')
            firstmiddle = request.form.get('m_name')
            lastname = request.form.get('l_name')
            email = request.form.get('email')
            print(firstname,firstmiddle,lastname,email)
            return redirect(url_for('login'))
    
    
    
    return render_template("registration.html")




if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
 

""" 
 print("😃 get the information ..............")
    firstname = request.form.get('f_name')
    print(firstname)

    firstmiddle = request.form.get('m_name')
    print(firstmiddle)

    lastname = request.form.get('l_name')
    print(lastname)

    email = request.form.get('email')
    print(email)

"""