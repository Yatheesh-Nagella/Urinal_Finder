def find_best_urinal(urinals):
    urinal_list = list(urinals)

    occupied = [i for i, u in enumerate(urinal_list) if u =='x']

    if len(occupied) == len(urinal_list):
        return -1
    
    empty = [i for i, u in enumerate(urinal_list) if u == '_']

    if not empty: 
        return -1
    
    best_positons = -1
    max_min_distance = -1
    
    for pos in empty:
        if not occupied:
            return 0 if pos == 0 else len(urinal_list) -1
        min_distance = min(abs(pos-occ) for occ in occupied)

        if min_distance > max_min_distance:
            max_min_distance = min_distance
            best_positons = pos

        return best_positons
    
print(find_best_urinal("X-X-X-X")) #
print(find_best_urinal("XXX")) #-1