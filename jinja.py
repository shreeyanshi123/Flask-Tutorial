# Jinja 2 template engine

'''
    {{ }} expressions to print output in html
    {%...%} condtions,for loops 
    {#..#} for comments
'''


from flask import Flask,render_template,request,redirect,url_for

app=Flask(__name__)


@app.route("/")
def welcome():
    return "<html><H1>Welcome to the flask course</H1></html>"


@app.route("/index",methods=['GET'])
def index():
    return render_template('index.html')


@app.route("/about")
def about():
    return render_template('about.html')



# @app.route('/submit',methods=['GET','POST'])
# def submit():
#     if request.method=='POST':
#         name=request.form['name']
#         return f"Hello {name}"
#     return render_template('form.html')


# variable rule
# @app.route('/success/<score>')
# def success(score):
#     return "The marks you got is "+score


# @app.route('/success/<int:score>')
# def success(score):
#     return "The marks you got is "+ str(score)

@app.route('/success/<int:score>')
def success(score):
    res=""
    if score>60:
        res="PASS"
    else:
        res="FAIL"

    return render_template('result.html',results=res)


@app.route('/successres/<int:score>')
def successres(score):
    res=""
    if score>60:
        res="PASS"
    else:
        res="FAIL"

    exp={'score':score,'res':res}

    return render_template('result1.html',results=exp)



@app.route('/fail/<int:score>')
def fail(score):
    return render_template('result1.html',results=score)


# if condition
@app.route('/successif/<int:score>')
def successIf(score):
    return render_template('result2.html',results=score)




@app.route('/submit',methods=['GET','POST'])
def submit():
    if request.method=='POST':
        average=0
        science = int(request.form['science'])
        maths = int(request.form['maths'])
        hindi = int(request.form['hindi'])
        english = int(request.form['english'])

        # Calculate total and average
        total = science + maths + hindi + english
        average = total / 4
        return redirect(url_for('successres',score=average))
    else:
        return render_template('getresults.html')



if __name__=="__main__":
    app.run(debug=True)