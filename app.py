from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/')
def fjkfkj():
    return render_template('web.html')
@app.route('/info',methods=['GET','POST'])
def fkfjkss():
    if(request.method=='POST'):
        try:
            num1=int(request.form['a'])
            num2=int(request.form['b'])
            r=num1+num2
            return render_template('web.html',result=r)
        except:
            return render_template('web.html',result='invalid input')
app.run()