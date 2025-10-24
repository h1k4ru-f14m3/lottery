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
    return render_template("pages/table_datas.html",list=ticket_man.all(filter_applied),logged_in=session.get('logged_in'))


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


@app.route("/check", methods=["POST", "GET"])
def check():
    if request.method == "POST":
        idToCheck = request.form.get('checkforID')

        # print(idToCheck)
        check_result = ticket_man.check_for(idToCheck)
        if check_result != "-1":
            if check_result == "1":
                return "Already Sold!"
            else:
                return "Not Sold!"

    return render_template("pages/check.html")


@app.route("/add", methods=["POST", "GET"])
def add():
    if not session.get('logged_in'):
        return redirect('/login')
    
    if request.method == "POST":
        user_id = request.form.get('id')
        user_name = request.form.get('name')
        user_number = request.form.get('phone_number')
        user_address = request.form.get('address')

        if ticket_man.check_for(user_id) != '0':
            return 'Ticket Already Sold!'    
        ticket_man.add_ticket(user_id, user_name, user_number, user_address)
        return 'Successfully added!'

    return render_template('pages/add_ticket.html')


@app.route("/reset", methods=["POST"])
def reset():
    idToReset = request.form.get('id')
    return ticket_man.reset_ticket(int(idToReset))