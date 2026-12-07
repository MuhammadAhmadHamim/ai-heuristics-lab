# Artificial Intelligence
# Lab 11

# Task 1
names = ['Sara', 'Ahmad', 'Ali']
doctors = ['A', 'B', 'C']

domains = {
    'Ahmad' : ['C', 'B'],
    'Sara' : ['A', 'B'],
    'Ali' : ['A', 'B']
}

constraints = {
    'Ahmad' : "Ahmad can't see Doctor A",
    'Sara' : "Sara prefers Doctor A"
}

assigned = set()    # To make sure one doctor isn't reassigned

doctor_of_Ahmad = ''
doctor_of_Sara = ''
doctor_of_Ali = ''

for i in range(3):
    if names[i] == 'Sara':
        
        if 'A' in domains['Sara'] and 'A' not in assigned:
            doctor_of_Sara = 'A'
        else:
            for doc in domains['Sara']:
                if doc not in assigned:
                    doctor_of_Sara = doc
                    break

        assigned.add(doctor_of_Sara)

    if names[i] == 'Ahmad':
        for doc in domains['Ahmad']:
            if doc not in assigned:
                doctor_of_Ahmad = doc
                break

        assigned.add(doctor_of_Ahmad)

    if names[i] == 'Ali':
        for doc in domains['Ali']:
            if doc not in assigned:
                doctor_of_Ali = doc
                break

        assigned.add(doctor_of_Ali)

print('Doctor of Ahmad:', doctor_of_Ahmad)
print('Doctor of Sara:', doctor_of_Sara)
print('Doctor of Ali:', doctor_of_Ali)

# Task 2
names = ['Sara', 'Ahmad', 'Ali']

domains = {
    'Ahmad' : ['AI', 'ML'],
    'Sara' : ['AI'],
    'Ali' : ['ML', 'DB']
}

assigned = set()    # Projects which are already assigned
done = []   # Students who already got a project

project_of_Ahmad = ''
project_of_Sara = ''
project_of_Ali = ''

for i in range(3):
    remaining = [n for n in names if n not in done]
    name = min(remaining, key= lambda x: len(domains[x]))   # MRV step

    if name == 'Sara':
        project_of_Sara = domains['Sara'][0]
        print(project_of_Sara, 'got assigned to Sara')
        assigned.add(project_of_Sara)

    if name == 'Ali':
        project_of_Ali = domains['Ali'][0]

        if project_of_Ali in assigned:
            project_of_Ali = domains['Ali'][1]

        print(project_of_Ali, 'got assigned to Ali')
        assigned.add(project_of_Ali)

    if name == 'Ahmad':
        project_of_Ahmad = domains['Ahmad'][0]

        if project_of_Ahmad in assigned:
            project_of_Ahmad = domains['Ahmad'][1]

        print(project_of_Ahmad, 'got assigned to Ahmad')
        assigned.add(project_of_Ahmad)

    done.append(name)

print('Projects of Ahmad:', project_of_Ahmad)
print('Projects of Sara:', project_of_Sara)
print('Projects of Ali:', project_of_Ali)

# Task 3
names = ['Sara', 'Ahmad', 'Ali']
Rooms = [1, 2, 3]

domains = {
    'Ahmad' : [2, 3],
    'Sara' : [1, 2],
    'Ali' : [1, 2]
}

Allocation = {}

LCV_counts = {
    'Sara' : [0, 0],
    'Ali' : [0, 0],
    'Ahmad' : [0, 0]
}

for name in names:
    remaining = [left for left in names if left != name]

    for idx, i in enumerate(domains[name]):
        for j in domains[remaining[0]]:
            if i == j:
                LCV_counts[name][idx] += 1

        for k in domains[remaining[1]]:
            if k == i:
                LCV_counts[name][idx] += 1

print(LCV_counts)

for name in names:
    best = min(LCV_counts[name])
    print(best)