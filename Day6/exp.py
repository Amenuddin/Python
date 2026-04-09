#exceptions
import logging
logging.basicConfig(level=logging.ERROR)

def exp():
    try:
        a=(5/0)
    except :
        logging.error("Error: Division by zero is not allowed.")

    finally:
        logging.error("Execution completed.")
exp()        

def m1():
    try:
        x=int(input("Enter a number: "))
        
    except ValueError:
        logging.error("invalid input")
    except ZeroDivisionError:
        logging.error("division by zero error")
    finally:
        logging.info("Execution completed.")

m1()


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
        print(f"Custom error occurred: {e}")

m2()