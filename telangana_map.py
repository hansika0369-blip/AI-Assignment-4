
districts = [
    "Adilabad","Kumuram Bheem","Nirmal","Mancherial","Nizamabad",
    "Jagitial","Peddapalli","Karimnagar","Rajanna Sircilla","Medak",
    "Sangareddy","Siddipet","Kamareddy","Warangal Urban","Warangal Rural",
    "Jangaon","Mahabubabad","Khammam","Bhadradri Kothagudem","Mulugu",
    "Jayashankar","Yadadri","Medchal","Hyderabad","Rangareddy",
    "Vikarabad","Mahabubnagar","Nagarkurnool","Wanaparthy",
    "Jogulamba Gadwal","Nalgonda","Suryapet","Narayanpet"
]

colors = [
    "Red","Green","Blue","Yellow","Orange","Pink","Purple","Brown","Cyan","Magenta",
    "Gold","Silver","Violet","Indigo","Coral","Turquoise","Lavender","Beige","Maroon",
    "Olive","Teal","Navy","Grey","Black","Lime","Peach","Mint","Amber","Chocolate",
    "Crimson","Khaki","Plum","Azure"
]

neighbors = {
    "Adilabad": ["Nirmal","Kumuram Bheem"],
    "Kumuram Bheem": ["Adilabad","Mancherial"],
    "Nirmal": ["Adilabad","Nizamabad"],
    "Nizamabad": ["Nirmal","Kamareddy","Jagitial"],
    "Karimnagar": ["Jagitial","Peddapalli","Rajanna Sircilla"],
    "Hyderabad": ["Medchal","Rangareddy"],
    "Rangareddy": ["Hyderabad","Vikarabad","Mahabubnagar"],
  "Nalgonda": ["Suryapet","Yadadri"],
    "Khammam": ["Bhadradri Kothagudem","Mahabubabad"]
}

def is_valid(district, color, assignment):
    if district in neighbors:
        for n in neighbors[district]:
            if n in assignment and assignment[n] == color:
                return False
    return True

def backtrack(assignment, index):
    if index == len(districts):
        return assignment

    district = districts[index]

    for color in colors:
        if color not in assignment.values():
            if is_valid(district, color, assignment):
                assignment[district] = color
                result = backtrack(assignment, index + 1)
                if result:
                    return result
 del assignment[district]

    return None

solution = backtrack({}, 0)

print("\nTelangana Map Coloring Solution:\n")
for d in solution:
    print(d, "->", solution[d])