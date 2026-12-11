def parse(instructions):
    
    mappings = dict()
    
    for i in instructions:
        
        point, location = i.split(' is ')
        
        if point not in mappings:
            mappings[point] = []
        
        if 'at' in location:
            coordinates = [int(n) for n in location[3:].split(',')]
            mappings[point].append(tuple(coordinates))
            
        elif 'from' in location:
            dists, reference = location.split(' from ')
            dists = tuple([int(n) for n in dists.split(',')])
            
            mappings[point].append((dists, reference))
            
            if reference not in mappings:
                mappings[reference] = []
                
            mappings[reference].append(((-dists[0], -dists[1]), point))
            
        else:
            references = location.split('between ')[1].split(' and ')
            
            mappings[point].append(('between', tuple(sorted(references))))
            
            if references[0] not in mappings:
                mappings[references[0]] = []
                
            if references[1] not in mappings:
                mappings[references[1]] = []
                
            mappings[references[0]].append(('from', tuple(sorted((point, references[1])))))
            mappings[references[1]].append(('from', tuple(sorted((point, references[0])))))
            
    return mappings
         
def update_names(mappings, replacements):
    
    olds = [r[1] for r in replacements]
    news = [r[0] for r in replacements]
    
    new_mappings = dict()
    
    subs = {r[1]: r[0] for r in replacements}
    
    for m in mappings:
        
        new_mappings[m] = []
        
        for method in mappings[m]:
            
            if isinstance(method[0], int):
                new_mappings[m].append(method)
            
            elif isinstance(method, str):
                
                new_mappings[m].append(method)
            
            elif isinstance(method[0], str):
                
                spacing, points = method
                p1, p2 = points
                                 
                if p1 in olds:
                    p1 = news[olds.index(p1)]
                if p2 in olds:
                    p2 = news[olds.index(p2)]
                    
                if spacing == 'between':
                    points = tuple(sorted((p1, p2)))
                else:
                    points = (p1, p2)
                    
                new_mappings[m].append((spacing, points))
                
            else:
                        
                distances, reference = method
                
                if reference in olds:
                    reference = news[olds.index(reference)]
                    
                new_mappings[m].append((distances, reference))
            
    return new_mappings, subs
            
    
def merge_mappings(mappings):

    to_merge = []
    changed = set()
    
    for m1 in mappings:
        for m2 in mappings:
            
            if m1 == m2:
                continue
            
            if m1 in changed or m2 in changed:
                continue
            
            if len(set(mappings[m1]).intersection(set(mappings[m2]))) > 0:
                to_merge.append((m1, m2))
                changed.add(m1)
                changed.add(m2)
                
    for m1, m2 in to_merge:
                        
        mappings[m1] += mappings[m2]
        del mappings[m2]
        
    mappings, new_subs = update_names(mappings, to_merge)
            
    return mappings, new_subs
    
def merge_synonyms(mappings):
    
    to_merge = []
    changed = set()
    
    for m in mappings:
                
        if m == 'WHFPVJ':
            print('WHFPVJ')
        
        if m in changed:
            continue
        
        for m1 in mappings[m]:
            
            if m1[0] == 'from':
                
                _, refs = m1
                
                r1, r2 = refs
                
                if r1 in changed or r2 in changed:
                    continue
                
                for m2 in mappings[r1]:
                    
                    if m2[0] != 'from':
                        continue
                    
                    if not m1[1][1] == m2[1][1]:
                        continue
                    
                    if m == r1 or m == r2 or r1 == r2:
                        continue
                    
                    if m == m2[1][0] and r1 == m1[1][0]:
                        to_merge.append((m, r1))
                        to_merge.append((m, r2))
                        changed.add(r1)
                        changed.add(r2)
                        changed.add(m)
                        break
                        
            
            for m2 in mappings[m]:
                        
                if m2 in changed:
                    continue
                
                if m1 == m2:
                    continue
            
                if isinstance(m1[0], int) or isinstance(m2[0], int):
                    continue
            
                elif m1[0] == 'between' and m2[0] == 'between':
                                        
                    spacing1, points1 = m1
                    m1p1, m1p2 = points1
                    
                    spacing2, points2 = m2
                    m2p1, m2p2 = points2
                    
                    if m1p1 != m2p1:
                        m1p1, m1p2 = m1p2, m1p1
                        
                    if m1p1 != m2p1:
                        m1p1, m1p2 = m1p2, m1p1
                        m2p1, m2p2 = m2p2, m2p1
                        
                    if m1p1 != m2p1 or m1p1 == m2p1:
                        continue
                    
                    if m1p1 in changed or m2p1 in changed:
                        continue
                    
                    to_merge.append((m1p1, m2p1))
                    changed.add(m1p1)
                    changed.add(m2p1)
                    
                elif m1[0] == 'from' and m2[0] == 'from':
                    
                    spacing1, points1 = m1
                    m1p1, m1p2 = points1
                    
                    spacing2, points2 = m2
                    m2p1, m2p2 = points2
                    
                    if m1p1 == m2p1:
                        
                    
                        if m1p2 in changed or m2p2 in changed:
                            continue
                        
                        to_merge.append((m1p2, m2p2))
                        changed.add(m1p2)
                        changed.add(m2p2)
                    
                    if m1p2 == m2p1 and m2p1 == m1p2:
                        
                        if m1p1 in changed or m1p2 in changed:
                            continue
                        
                        if m != m1p1:
                        
                            to_merge.append((m, m1p1))
                            changed.add(m1p1)
                            changed.add(m)
                            
                        if m != m1p2:
                            to_merge.append((m, m1p2))
                            changed.add(m1p2)
                            changed.add(m)
                        
                    
                elif isinstance(m1[0], tuple) and isinstance(m2[0], tuple):
                    
                    if m1[0] != m2[0] or m1[1] == m2[1]:
                        continue
                    
                    if m1[1] in changed or m2[1] in changed:
                        continue
                    
                    to_merge.append((m1[1], m2[1]))
                    changed.add(m1[1])
                    changed.add(m2[1])
                    
    print('did it')
                    
    for m1, m2 in to_merge:
                            
        mappings[m1] += mappings[m2]
        del mappings[m2]
            
    mappings, new_subs = update_names(mappings, to_merge)
                
    return mappings, new_subs

def add_parallellograms(mappings):
    
    to_add = []
    
    for m in mappings:
        
        for method in mappings[m]:
            
            if not method[0] == 'between':
                continue
            
            ref1, ref2 = method[1]
            
            for m1 in mappings[ref1]:
                
                if not isinstance(m1[-1], str):
                    continue
                
                for m2 in mappings[ref2]:
                    if not isinstance(m2[-1], str):
                        continue
                    
                    dists1, point1 = m1
                    dists2, point2 = m2
                    
                    if dists1 != dists2:
                        continue
                    
                    for m3 in mappings[point1]:
                        
                        if not m3[0] == 'from':
                            continue
                        
                        if m3[1][1] == point2:
                            to_add.append((m, (dists1, m3[1][0])))
                            break
                                
    for add in to_add:
        
        target, method = add
        if method not in mappings[target]:
            mappings[target].append(method)
        
    
 
def merge_relative_points(mappings):
    
    searched = set()
    
    
    for m in mappings:
        
        if m in searched:
            continue
    
        relative_distances = []    
    
        for method in mappings[m]:
            
            queue = []
            
            if not isinstance(method[0], tuple):
                continue
            
            dists, reference = method
            
            queue.append((dists, reference))
            
            while len(queue) > 0:
                
                dists, reference = queue.pop(0)
                x, y = dists
                
                if reference in searched:
                    continue
                
                searched.add(reference)
                
                relative_distances.append((dists, reference))
                
                
                for ref_method in mappings[reference]:
                    
                    if not isinstance(ref_method[0], tuple):
                        continue
                    
                    ref_dists, new_ref = ref_method
                    rx, ry = ref_dists
                    
                    queue.append(((x + rx, y + ry), new_ref))
        
        for r1 in relative_distances:
            for r2 in relative_distances:
                if r1 == r2:
                    continue
                r1d, r1ref = r1
                r2d, r2ref = r2
                
                if r1d == r2d:
                    print(f'{r1ref}, {r2ref}')
                        
    
def get_point_coordinates(mappings):
    
    changed = False
    
    for m in mappings:
        
        coordinates = -1
        
        if isinstance(mappings[m][0][0], int):
            continue
        
        for method in mappings[m]:
            
            if isinstance(method[0], int):
                coordinates = method
                break
            
            elif isinstance(method[0], str):
                
                spacing, points = method
                p1, p2 = points
                
                ref1 = mappings[p1][0]
                ref2 = mappings[p2][0]
                            
                if not isinstance(ref1[0], int):
                    continue
                
                if not isinstance(ref2[0], int):
                    continue
                
                changed = True
                
                if spacing == 'between':
                    
                    coordinates = ((ref1[0] + ref2[0]) // 2, (ref1[1] + ref2[1]) // 2)
                    break
                                        
                else:
                    
                    x_dif = ref1[0] - ref2[0]
                    y_dif = ref1[1] - ref2[1]
                    
                    coordinates = (ref1[0] + x_dif, ref1[1] + y_dif)
                    break
                
            else:
                        
                distances, reference = method
                                                                    
                reference_coordinates = mappings[reference][0]
                
                if not isinstance(reference_coordinates[0], int):
                    continue
                                            
                coordinates = (reference_coordinates[0] + distances[0], reference_coordinates[1] + distances[1])
                changed = True        
                
                break
                    
        if coordinates != -1:
            mappings[m] = [coordinates] + mappings[m]
            
    return changed

# Open file and read as lines
file = open('input.txt', 'r')
instructions = [line.strip() for line in file.readlines()]

mappings = parse(instructions)

mappings, subs = merge_mappings(mappings)
 
mappings, new_subs = merge_synonyms(mappings)
subs |= new_subs


mappings, new_subs = merge_synonyms(mappings)
subs |= new_subs


mappings, new_subs = merge_synonyms(mappings)
subs |= new_subs


mappings, new_subs = merge_synonyms(mappings)
subs |= new_subs

add_parallellograms(mappings)

get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)

add_parallellograms(mappings)

get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)

add_parallellograms(mappings)
mappings, _ = merge_synonyms(mappings)

mappings, _ = merge_mappings(mappings)
 
mappings, _ = merge_synonyms(mappings)

mappings, _ = merge_mappings(mappings)
 
mappings, _ = merge_synonyms(mappings)

add_parallellograms(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)
add_parallellograms(mappings)
merge_relative_points(mappings)
merge_relative_points(mappings)
merge_relative_points(mappings)

add_parallellograms(mappings)
mappings, _ = merge_mappings(mappings)
 
mappings, _ = merge_synonyms(mappings)

mappings, _ = merge_mappings(mappings)
 
mappings, _ = merge_synonyms(mappings)
add_parallellograms(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)
get_point_coordinates(mappings)



for m in mappings:
    
    print(f'{m}: {set(mappings[m])}')
            
        
        
print()
print(mappings['X'])
#15626, 10619