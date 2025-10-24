import sqlite3

class Ticket:
    def __init__(self, ticket_id, ticket_name, ticket_phone_number, ticket_address, ticket_sold):
        self.id = ticket_id
        self.name = ticket_name
        self.phone_number = ticket_phone_number
        self.address = ticket_address
        self.sold = ticket_sold


class TicketManager:
    def __init__(self, db_path):
        self.db = db_path


    def is_sold(self, column, param):
        db = sqlite3.connect(self.db)
        db_cur = db.cursor()
        db_query = f"SELECT sold FROM tickets WHERE {column} = ?"
        db_cur.execute(db_query, (param,))
        db_data = db_cur.fetchall()

        return bool(db_data[0][0])
    

    def search(self, column, param):
        db = sqlite3.connect(self.db)
        db_cur = db.cursor()

        db_query = f"SELECT id, name, phone_number, address, sold FROM tickets WHERE {column} = ?"

        db_cur.execute(db_query, (param,))
        db_data = db_cur.fetchall()

        return Ticket(f'{db_data[0][0]:04d}', db_data[0][1], db_data[0][2], db_data[0][3], db_data[0][4])
    

    def add_ticket(self, id, name, phone_num, address):
        db = sqlite3.connect(self.db)
        db_cur = db.cursor()
        db_query = "UPDATE tickets SET name = ?, phone_number = ?, address = ?, sold = 1 WHERE id = ?"

        db_cur.execute(db_query, (name, phone_num, address, id))
        db.commit()
        return '1'
    
    
    def reset_ticket(self, id):
        db = sqlite3.connect(self.db)
        db_cur = db.cursor()
        db_query = "UPDATE tickets SET name = NULL, phone_number = NULL, address = NULL, sold = 0 WHERE id = ?"

        db_cur.execute(db_query, (id,))
        db.commit()
        return '1'

    

    def all(self, filter='none'):
        all_data = []

        db = sqlite3.connect(self.db)
        db_cur = db.cursor()
        db_query = "SELECT * FROM tickets"

        if filter != 'none':
            db_query += f" WHERE {filter}"

        # print(db_query)

        db_cur.execute(db_query)
        response = db_cur.fetchall()

        for row in response:
            all_data.append(Ticket(f'{row[0]:04d}',row[1],row[2],row[3],row[4]))

        return all_data
    

    def check_for(self,inputID):
        data_list = self.all()
        input_data = int(inputID)

        for row in data_list:
            if f'{input_data:04d}' == row.id:
                return str(row.sold)
            
        return '-1'