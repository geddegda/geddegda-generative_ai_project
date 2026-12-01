users = [{"username" : "guillaume", "password" : "1234"},
         {"username" : "john", "password" : "1234"}
         ]

def login(user, password):
    for individual in users:
        if user == individual["username"]:
            if password == individual["password"]:
                #print(f" Logging in ... {individual["username"]} and {individual["password"]}")
                return True
            else:
                return False
        else:
            pass
