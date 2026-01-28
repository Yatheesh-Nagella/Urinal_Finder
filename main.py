def find_best_urinal(urinals):
    # handle empty input
    if not urinals:
        return -1
    
    urinals = list(urinals.lower())

    # find occupied spots
    occupied = [i for i, u in enumerate(urinals) if u == 'x']
    # find empty spots
    empty = [i for i, u in enumerate(urinals) if u == '_']

    # no empty urinals = can't use bathroom
    if not empty:
        return -1
    
    # if everything's free, just grab a corner
    if not occupied:
        # corners are preferred, otherwise take first empty
        return 0 if 0 in empty else (len(urinals) - 1 if len(urinals) - 1 in empty else empty[0])
    
    # find the empty spot that's farthest from everyone
    best_pos = -1
    best_distance = -1
    
    for pos in empty:
        # how close is the nearest person?
        closest = min(abs(pos - occ) for occ in occupied)
        
        # if this spot is better, remember it
        if closest > best_distance:
            best_distance = closest
            best_pos = pos
    
    return best_pos


# test it out
if __name__ == '__main__':
    print("Quick Test:")
    print("-" * 40)
    
    tests = [
        ("x_x_x", "alternating people"),
        ("xxx", "all taken"),
        ("___", "empty row"),
        ("x__", "occupied on left"),
        ("__x", "occupied on right"),
        ("x_x", "two taken"),
    ]
    
    for urinal_row, desc in tests:
        res = find_best_urinal(urinal_row)
        print(f"{urinal_row:10} → position {res:2}  ({desc})")