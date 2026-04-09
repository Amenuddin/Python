import logging
logging.basicConfig(level=logging.ERROR)

class myerror(Exception):
    pass
# raise myerror("custom error")

def m2():
    #call exception
    try:
        age=16
        if age<18:
            raise myerror("custom error")
    except myerror as e:
        logging.error(f"Custom error occurred: {e}")

m2()