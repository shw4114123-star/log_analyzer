from reader import path_to_the_file

def port_sensitive(path):
    listi = path_to_the_file(path)
    port_list = [port for port in listi if port[3] in ("3389","23","22")]
    return port_list

