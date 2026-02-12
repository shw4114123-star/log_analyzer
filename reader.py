def path_to_the_file(path):
    with open(path,"r") as file:
        lists = [listi.strip().split(",") for listi in file]
        return lists

def amount_ip(path):
    listi = path_to_the_file(path)
    list_ip = [ip[1] for ip in listi]
    loop_dict1 = {ip:list_ip.count(ip) for ip in set(list_ip)}
    return loop_dict1