from flask import Flask,render_template,request,redirect,url_for

app=Flask(__name__)

@app.route("/")
def welcome():
    return "<html><H2>Welcome to the Flask Course<H2></html>"


@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/about')
def  about():
     return render_template('about.html')
 
@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form['name']
        return f"Hello {name} Welcome to Flask Framework "
    
    return render_template('form.html')   



    
   
@app.route('/success/<int:score>')
def success(score):
    res=""
    if score>=50:
       res="PASSED"
    else:
       res="FAILED"   
    return render_template('result.html',results=res)  

@app.route('/successres/<int:score>')
def successres(score):
    res=""
    if score>=50:
       res="PASSED"
    else:
       res="FAILED"  
    exp={"score":score,"res":res}    
    return render_template('result1.html',results=exp)  

@app.route('/successif/<int:score>')
def successif(score):
   
    
    return render_template('result.html',results=score)  

@app.route('/fail/<int:score>')
def fail(score):
    
    
    return render_template('result.html',results=score) 
@app.route('/submit',methods=['POST','GET']) 
def submit():
    total=0
    if request.method == 'POST':
        math = float(request.form['math'])
        science = float(request.form['science'])
        english = float(request.form['english'])
        total = (math + science + english)/3
    else:
        return render_template('getresult.html')  

       
    return redirect(url_for("successres",score=total))

    
if __name__=='__main__':
    app.run(debug=True)

    