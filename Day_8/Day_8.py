# Day 8 solution

class Coord():
    def __init__(self, x,y,z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"({self.x} , {self.y} , {self.z})"
def distance(c1,c2):
    return (c1.x - c2.x)**2 + (c1.y - c2.y)**2 + (c1.z - c2.z)**2

def answer():
    '''
    Given n coords, find nearest coords, combine into a circuit, repeat
    with next pair of nearest coords. 

    def distance(c1,c2):
        return (c1.x - c2.x)**2 + (c1.y - c2.y)**2 + (c1.z - c2.z)**2

    Brute force find between each pair distance. Save into list[(dist, 1st coord, 2nd coord)]
    for i in range(len(coord_list)):
        for j in range(i, len(coord_list)):
            dist_list.append((distance(coord_list[i],coord_list[j]), coord_list[i], coord_list[j]))

    sort above by distance

    circuits = []
    for c in dist_list:
        new_circuit = (c[1],c[2])
        c_ptr = 0
        while c_ptr < len(circuits):
            if c[1] in circuits[c_ptr] or c[2] in circuits[c_ptr]:
                while len(circuits[c_ptr]) > 0:
                    new_circuit.add(circuits[c_ptr].pop(0))
                circuits.pop(c_ptr)
                continue
            c_ptr += 1
            
        circuits.append(new_circuit)

    sort circuits based on len of sets
        

    '''

    with open("Day_8/input.txt") as f:
        coord_list = []
        for line in f:
            line = line.strip('\n')
            coordinates = line.split(',')
            nC = Coord(int(coordinates[0]),int(coordinates[1]),int(coordinates[2]))
            coord_list.append(nC)

    dist_list = []
    for i in range(len(coord_list)):
        for j in range(i+1, len(coord_list)):
            dist_list.append((distance(coord_list[i],coord_list[j]), coord_list[i],coord_list[j]))
    dist_list_sorted = sorted(dist_list, key = lambda x: x[0])

    # print(dist_list_sorted)
    circuits = []
    count = 0
    for c in dist_list_sorted:
        if count >= 1000:
            break
        new_circuit = set((c[1],c[2]))
        c_ptr = 0
        while c_ptr < len(circuits):
            if c[1] in circuits[c_ptr] or c[2] in circuits[c_ptr]:
                while len(circuits[c_ptr]) > 0:
                    new_circuit.add(circuits[c_ptr].pop())
                circuits.pop(c_ptr)
                continue
            c_ptr += 1
            
        circuits.append(new_circuit)
        count += 1
    
    # print(circuits)

    circuits_sorted = sorted(circuits, key = lambda x: -1* len(x))
    # print(circuits_sorted)
    ans = 1
    for times in range(3):
        ans *= len(circuits_sorted[times])
    return ans

def answer_part_2():
    with open("Day_8/input.txt") as f:
        coord_list = []
        for line in f:
            line = line.strip('\n')
            coordinates = line.split(',')
            nC = Coord(int(coordinates[0]),int(coordinates[1]),int(coordinates[2]))
            coord_list.append(nC)

    dist_list = []
    for i in range(len(coord_list)):
        for j in range(i+1, len(coord_list)):
            dist_list.append((distance(coord_list[i],coord_list[j]), coord_list[i],coord_list[j]))
    dist_list_sorted = sorted(dist_list, key = lambda x: x[0])

    # print(dist_list_sorted)
    circuits = []
    used_coords = set()
    for i in range(len(dist_list_sorted)):
        
        if len(used_coords) == 1000 and len(circuits) == 1:
            last_connection = dist_list_sorted[i-1]
            break
        c = dist_list_sorted[i]
        new_circuit = set((c[1],c[2]))
        c_ptr = 0
        while c_ptr < len(circuits):
            if c[1] in circuits[c_ptr] or c[2] in circuits[c_ptr]:
                # unique1 = False
                while len(circuits[c_ptr]) > 0:
                    new_circuit.add(circuits[c_ptr].pop())
                circuits.pop(c_ptr)
                continue
            c_ptr += 1
        used_coords.add(c[1])
        used_coords.add(c[2])
        circuits.append(new_circuit)
        
    
    return last_connection[1].x * last_connection[2].x


if __name__ == '__main__':
    print(answer())
    print(answer_part_2())