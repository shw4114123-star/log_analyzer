def path_to_the_file(path):
    with open("network_traffic.log","r") as file:
        lists = [listi.splitlines() for listi in file]
        return lists
