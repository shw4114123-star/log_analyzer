def path_to_the_file(path):
    with open(path,"r") as file:
        lists = [listi.strip().split(",") for listi in file]
        return lists
