from reader import path_to_the_file

def large_or_normal(path):
    listi = path_to_the_file(path)
    packet_list = [packet[1]+":"+"LARGE" if int(packet[-1])>5000 else packet[1]+":"+"NORMAL" for packet in listi ]
    return packet_list