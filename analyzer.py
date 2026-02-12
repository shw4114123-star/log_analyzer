from checks import check_ip,port_sensitive,large_packet,night_activity

def dict_suspicions(path):
    ip = {ip[1]:"EXTERNAL_IP" for ip in check_ip(path)}
    port = {port[1]:"SENSITIVE_PORT" for port in port_sensitive(path)}
    packet = {packet[1]:"LARGE_PACKET" for packet in large_packet(path)}
    night = {night[1]:"NIGHT_ACTIVITY" for night in night_activity(path)}
    listi = [ip,port,packet,night]
    dicti = {}
    for dict1 in listi:
        for key,value in dict1.items():
            if key not in dicti:
                dicti[key] = []
            dicti[key].append(value)
    return dicti

def filtering_suspicions(path):
    dicti = dict_suspicions(path)
    dicti2 = {key:value for key,value in dicti.items() if len(value)>2}
    return dicti2
