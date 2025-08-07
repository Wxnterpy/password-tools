class PasswordManager:

    """Try to model a password manager that saves certain information."""

    def __init__(self):
        
        self.passwords = {}
    
    def add_login(self, source, username, password):
        """Let the user add another login for a certain webside or programm."""

        self.passwords[username] = {"source": source, "password": password}
    
    def remove_login(self, username):
        """Let the user remove a login for a certain webside or programm."""

        if username in self.passwords:
            self.passwords.pop(username)
            print(f"Your login from {username} got deleted!")
        else:
            print(f"no login found for {username}!")
    
    def show_logins(self):
        """Let the user view the saved logins."""

        print(f"\nYour saved logins are:\n")
        for username, info in self.passwords.items():
            print(f"Username: {username}")
            print(f"Service: {info['source']}")
            print(f"Password: {info['password']}")



        


        

    
