def to_simple_string(text):
    return f"+{text}\r\n".encode("utf-8")

def to_bulk_string(text):
    return f"${len(text)}\r\n{text}\r\n".encode("utf-8")

def to_integer(number):
    return f":{number}\r\n".encode("utf-8")
    