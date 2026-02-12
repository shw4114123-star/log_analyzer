def path_to_the_file(path):
    with open(path,"r") as file:
        lists = [listi.strip().split(",") for listi in file]
        return lists

def amount_ip(path):
    listi = path_to_the_file(path)
    list_ip = [ip[1] for ip in listi]
    loop_dict_ip = {ip:list_ip.count(ip) for ip in set(list_ip)}
    return loop_dict_ip

def port_protocol(path):
    listi = path_to_the_file(path)
    loop_dict_port = {packet[3]:packet[4] for packet in listi}
    return loop_dict_port