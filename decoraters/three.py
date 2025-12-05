from loginstatus import login_req
def home_page(is_login):
    print("Home page")

def products(is_login):
    print("Products page")  

@login_req   
def orders(is_login):
    print("Orders page")   

def profile(is_login):
    print("Profile page")    

home_page(False)
products(False)
orders(False)
profile(False)