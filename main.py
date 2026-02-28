def errorcode(x):
    if x == 500:
        return "Internal Server Error"
    elif x == 501:
        return "Not Implemented"
    elif x == 502:
        return "Service Temporarily Overloaded"
    elif x == 503:
        return "Service Unavailable"
    elif x == 400:
        return "Bad Request"
    elif x == 401:
        return "Unauthorised"
    elif x == 403:
        return "Forbidden"
    elif x == 404:
        return "Not Found"
x = int(input("Enter your internet codes : "))
print(x," = ",errorcode(x))
