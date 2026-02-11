from reader import path_to_the_file

def check_ip(path):
    q = path_to_the_file(path)
    external_ip = [w[1] for w in q if not w[1].startswith(("192.168","10."))]
    return external_ip

