from flask import Flask, render_template, redirect, request, session
from flask_session import Session
from functions.tickets import TicketManager
from functions.global_vars import server_ip, url_prefix
from functions.qrcode_gen import gen_n_decode
from datetime import timedelta
from functions.admin import authenticate

app = Flask(__name__)
app.config["TEMPLATE_AUTO_RELOAD"] = True
# app.config["APPLICATION_ROOT"] = "/sorter"
ticket_man = TicketManager('data.db')

# Uncomment the following if you want to use sessions
# 
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
app.permanent_session_lifetime = timedelta(hours=1)
Session(app)

@app.route("/")
def index():
    if not session.get('logged_in'):
        return redirect("/login")
        
    logged_in = session.get('logged_in')
    list_data = ticket_man.all()
    return render_template("pages/index.html",list=list_data,logged_in=logged_in)
    
@app.route("/ticket")
def render_ticket():
    ticket_id = request.args.get('id')
    ticket = ticket_man.search('id', ticket_id)

    qr_data = server_ip + url_prefix + "/ticket?id=" + ticket_id

    # if not ticket.sold:
    #     return redirect('/')
    
    return render_template("pages/ticket.html", ticket=ticket, qr_data=gen_n_decode(qr_data))


@app.route("/filter")
def render_table_filter():
    filter_type = request.args.get("type").lower()
    print(filter_type)
    filter_applied = str()

    if filter_type == 'sold':
        filter_applied = 'sold = 1'
    elif filter_type == 'not sold':
        filter_applied = 'sold = 0'
    elif filter_type == 'all':
        filter_applied = 'none'

    print(filter_applied)
    return render_template("pages/table_datas.html",list=ticket_man.all(filter_applied))


@app.route("/login", methods=["GET", "POST"])
def login():
    html_file = "pages/login.html"
    if session.get('logged_in'):
        return redirect("/")

    if request.method == "POST":
        password = request.form.get("password")

        return_value = authenticate(password)
        if return_value:
            session['logged_in'] = True
            return redirect("/")
        return render_template(html_file, message="Invalid Password!")

    return render_template(html_file)

@app.route("/logout")
def logout():
    session.pop('logged_in')
    return redirect("/")