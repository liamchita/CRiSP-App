import json

def create_dict(array):
    for item in array:
        item = item.strip()
    recipe_dict = {"name": array[0][0], "time": array[0][1], "meal_prep": array[0][2], "Diatery_type": array[0][3], "Main_ingredient": array[1], "Other_Ingredients": array[2], "Macros": array[3], "Utensils": array[4], "Instructions": array[5][0], "Extra_info": array[5][1]}
    return recipe_dict

def parse_line(line):
    c, final_list, n = 1, [], len(line)

    while line[c] != ']':
        string = ""

        while line[c] != ',' and line[c] != ']':
            
            if line[c] == "[": # Checks if there is a nested list
                string, length = parse_line(line[c:])
                c = c + length

            else:
                string += line[c]
            
            if (c + 1) < n:
                c += 1
            
        if line[c] == ',' and (c + 1) <= n:
            c += 1

        final_list.append(string) 

    return final_list, c

def convert_file(file_name: str):
        all_dict = []

        with open(file_name, 'r') as f:
             for line in f:
                data, _ = parse_line(line)
                data_dict = create_dict(data)
                all_dict.append(data_dict)

        with open("recipes.json", "w", encoding="utf-8") as j:
            json.dump(all_dict, j, indent=2, ensure_ascii=False)

convert_file("recipes_1000_2.txt")