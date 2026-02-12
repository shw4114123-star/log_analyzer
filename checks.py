from reader import path_to_the_file

def check_ip(path):
    listi = path_to_the_file(path)
    external_ip = [ip_list for ip_list in listi if not ip_list[1].startswith(("192.168","10."))]
    return external_ip

def port_sensitive(path):
    listi = path_to_the_file(path)
    port_list = [port for port in listi if port[3] in ("3389","23","22")]
    return port_list

def large_packet(path):
    listi = path_to_the_file(path)
    list_big_packet = [big for big in listi if int(big[-1]) > 5000]
    return list_big_packet

def night_activity(path):
    listi = path_to_the_file(path)
    list_night = [night for night in listi if night[0].split()[1].startswith(("00","01","02","03","04","05"))]
    return list_night
