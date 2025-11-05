from flask import Flask

"it creates an instance of the Flask class, which will be your WSGI application"



app=Flask(__name__)


@app.route("/")
def welcome():
    return "I don't want to stay in this college there is just no happiness here. and most importanlty my happiness here is tied to one person who cannot be available for me. I don;t even know if he loves me or not but my heart says he don't his actions when we meet that too if i plan then will be liek he loves me but the meeting is planned by me messages me when he is convininevt talks to me like he is my owner askes my body is everything really okay or am i again overthinking is love was always this painful????and when will this ende the thought of losing him also scares me to my core then i will have  literally no one in this college to talk with because if it ends it will end for forever. I just want to escape escape from here.why did god do this to me? and i don;t think such things at home  "



@app.route("/index")
def index():
    return "Welcome to index page"

if __name__=="__main__":
    app.run()