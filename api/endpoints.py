class Endpoints:
    BASE_URL = "https://stellarburgers.education-services.ru"
    
    GET_INGREDIENTS = f"{BASE_URL}/api/ingredients"
    
    CREATE_ORDER = f"{BASE_URL}/api/orders"
    GET_ALL_ORDERS = f"{BASE_URL}/api/orders/all"
    GET_USER_ORDERS = f"{BASE_URL}/api/orders"
    
    REGISTER = f"{BASE_URL}/api/auth/register"
    LOGIN = f"{BASE_URL}/api/auth/login"
    LOGOUT = f"{BASE_URL}/api/auth/logout"
    REFRESH_TOKEN = f"{BASE_URL}/api/auth/token"
    GET_USER = f"{BASE_URL}/api/auth/user"
    UPDATE_USER = f"{BASE_URL}/api/auth/user"
    DELETE_USER = f"{BASE_URL}/api/auth/user"
    
    PASSWORD_RESET = f"{BASE_URL}/api/password-reset"
    PASSWORD_RESET_CONFIRM = f"{BASE_URL}/api/password-reset/reset"