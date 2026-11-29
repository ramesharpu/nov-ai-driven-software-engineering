class Login:
    """Demonstrate a basic username-and-password login flow.
    
    The `Login` class stores credentials, checks them in `authenticate()`, and
    returns a success or failure message from `login()`. Authentication currently
    uses hard-coded example credentials and is intended for demonstration only,
    not production use.
    """
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def authenticate(self):
        """Check whether the stored credentials match the demo account.
    
        Returns:
            bool: `True` if the credentials are accepted; otherwise, `False`.
    
        Note:
            This uses hard-coded example credentials and is not suitable for
            production authentication.
        """

        if self.username == "admin" and self.password == "password":
            return True
        return False

    def login(self):
        """Return a message indicating whether authentication succeeded.
    
        Returns:
            str: "Login successful" if `authenticate()` is truthy;
                 otherwise, "Login failed".
        """
        if self.authenticate():
            return   # returns a success message if authentication is successful
        else:
            return "Login failed" # returns a failure message if authentication fails
