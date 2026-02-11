from reader import path_to_the_file

def check_ip(path):
    listi = path_to_the_file(path)
    external_ip = [ip_list[1] for ip_list in listi if not ip_list[1].startswith(("192.168","10."))]
    return external_ip

