
class RegisterMessages:
    """Mensagens e títulos esperados da página de Registro de Usuário do ParaBank."""
    
    CUSTOMER_CREATED_TITLE_SUBSTRING = "Customer Created"
    REGISTRATION_SUCCESS_MSG = "Your account was created successfully. You are now logged in."
    WELCOME_STANDARD_USER = "Welcome Maria Silva"

    PASSWORDS_MISMATCH_ERROR = "Passwords did not match."
    USERNAME_EXISTS_ERROR = "This username already exists."

    REQUIRED_FIELD_ERRORS = {
        "First Name": "First name is required.",
        "Last Name": "Last name is required.",
        "Address": "Address is required.",
        "City": "City is required.",
        "State": "State is required.",
        "Zip Code": "Zip Code is required.",
        "SSN": "Social Security Number is required.",
        "Username": "Username is required.",
        "Password": "Password is required.",
        "Confirm": "Password confirmation is required.",
    }

    ALL_REQUIRED_ERRORS = set(REQUIRED_FIELD_ERRORS.values())

    PARTIAL_CREDENTIALS_ERRORS = ALL_REQUIRED_ERRORS - {
        REQUIRED_FIELD_ERRORS["Username"],
        REQUIRED_FIELD_ERRORS["Password"],
    }
