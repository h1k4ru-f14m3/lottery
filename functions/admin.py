import bcrypt

default_pass = 'Lottery@301_102'
pass_hash = ''

def initialize_pass():
    global pass_hash
    salt = bcrypt.gensalt(rounds=12)
    byte_pass = default_pass.encode("utf-8")
    pass_hash = bcrypt.hashpw(byte_pass, salt)


def authenticate(to_check):
    given_pass = to_check.encode('utf-8')
    return bcrypt.checkpw(given_pass, pass_hash)
    