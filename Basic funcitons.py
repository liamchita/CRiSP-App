recipes_dict = {}

class Recipe:
    def __init__(self, name, time, meal_prep, dietary_type, main_ingredients, other_ingredients, macros, utensils, instructions, extra_info):
        self.name = name
        self.time = time
        self.meal_prep = meal_prep
        self.dietary_type = dietary_type
        self.main_ingredients = main_ingredients
        self.other_ingredients = other_ingredients
        self.macros = macros
        self.utensils = utensils
        self.instructions = instructions
        self.extra_info = extra_info

def add_to_dict(array):
    new_recipe = Recipe(array[0][0], array[0][1], array[0][2], array[0][3], array[1], array[2], array[3], array[4], array[5][0], array[5][1])

    recipes_dict[array[0][0].lower()] = new_recipe

def parse_line(line):
    c, final_list, n = 1, [], len(line)

    while line[c] != ']':
        item = ""

        while line[c] != ',' and line[c] != ']':
            if line[c] == "[":  # nested list
                item, length = parse_line(line[c:])
                c = c + length
            else:
                item += line[c]

            if (c + 1) < n:
                c += 1

        if line[c] == ',' and (c + 1) <= n:
            c += 1

        if isinstance(item, str):
            item = item.strip()
        final_list.append(item)

    return final_list, c

def download_recipe_data(name) -> None:

    if name in recipes_dict:
        print("Recipe already downloaded")
        return

    f = open("recipes_1000_2.txt", 'r')

    for recipe in f:

        string = ""
        c = 2 # Starts at the third character because we know that the first two characters of every line are '[[' so we just skip them
        found = False

        
        while recipe[c] != ',' and c < (len(recipe) * 0.25):
            string += recipe[c].lower()
            c += 1

        if name != "all":
            if string == name:
                recipe_array, _ = parse_line(recipe.rstrip('\n').replace('\\n', '\n'))
                found  =True
                break
        else:
            recipe_array, _ = parse_line(recipe.rstrip('\n').replace('\\n', '\n'))
            add_to_dict(recipe_array)
            
            print(f"Succesfully downloaded recipe: {string}")

    f.close()

    if found == False and name != "all":
        print("Recipe not in dataset")
    else:
        add_to_dict(recipe_array)
        print(f"Succesfully ownloaded recipe: {string}")

def sort_by(array, desc=False):
    swapped = True

    while swapped:

        n = len(array)
        swapped = False

        for i in range(n - 1):

            if (array[i].name.lower() > array[i + 1].name.lower()) ^ desc:

                array[i], array[i + 1] =  array[i + 1], array[i]
                swapped = True
        n -= 1

    return array

def show_recipe(recipe: Recipe):
    main_ing = ""
    other_ing = ""
    utensils = ""
    
    for ing in recipe.main_ingredients:
        main_ing = main_ing + ing + ", "

    for ing in recipe.other_ingredients:
        other_ing = other_ing + ing + ", "

    for ut in recipe.utensils:
        utensils = utensils + ut + ", "


    print(f"""
| {recipe.name} -- {recipe.time}min -- Meal preping: {recipe.meal_prep} -- {recipe.dietary_type}
|
| --Macros--
| Protein: {recipe.macros[0]}
| Carbohydrates: {recipe.macros[1]}
| Calories: {recipe.macros[2]}
|
| --Main Ingredients--
| {main_ing[:-2]}
|
| --Other Ingredients--
| {other_ing[:-2]}
|
| --Utensils--
| {utensils[:-2]} 
|
--Instructions--
{recipe.instructions}

--Extra Info--
{recipe.extra_info}
""")

def find_intersection(items, max_extra, max_total, sort_dir, dietary_type, meal_prep, max_time):
    targets = set(items)
    initial = 0
    final = 0
    compatible = []
    ACCEPTED = {"vegan": {"vegan"},
                "vegetarian": {"vegan", "vegetarian"},
                "pescetarian": {"vegan", "vegetarian", "pescetarian"},
                "none": {"vegan", "vegetarian", "pescetarian", "none"}}

    for obj in recipes_dict.values():

        found = targets.intersection(obj.main_ingredients)
        if not found:
            continue

        initial += 1
        print(obj.name, len(obj.main_ingredients), found)
        l = len(obj.main_ingredients)

        if  obj.dietary_type not in ACCEPTED[dietary_type]:
            continue

        if meal_prep and not obj.meal_prep:
            continue

        if int(obj.time[:2]) > max_time:
            continue

        if l > max_total:
            continue

        if l - len(found) > max_extra:
            continue
        final += 1

        compatible.append(obj)

    compatible = sort_by(compatible, sort_dir)

    for obj in compatible:
        print(obj.name)
    print(f"Initially accepted: {initial} -- Final (after filters): {final}")

def find_compatibility():
        accepted = []
        done = False

        while not done:

            recipe = str(input("Input the name of the recipe to add to accepted (Type \"Done\" when you have finished adding to accepted): ")).lower()

            if recipe == "done":
                break

            if len(accepted) == 0:
                accepted = recipes_dict.get(recipe).main_ingredients
            else:
                for ing in recipes_dict.get(recipe).main_ingredients:
                    accepted.append(ing)

        max_extra = int(input("Please set the maximum number of extra ingridients a recipe can have to be compatible: "))
        max_total = int(input("Please set the maximum number of ingridients a recipe can have: "))
        sort_dir = str(input("How do you want the results to be sorted by? (asc/desc): ")).lower()
        dietary_type = str(input("Any dietary type required? (vegetarian/pescetarian/vegan/none): ")).lower()
        meal_prep = bool(input("Meal preping required? (True/False): "))
        max_time = int(input("Please set the maximum time a recipe can take: "))


        if sort_dir == "desc":
            dir = False     

        elif sort_dir == "asc":
            dir = True

        find_intersection(accepted, max_extra, max_total, dir, dietary_type, meal_prep, max_time)

while True: # press ctr C to stop execution
    print("""
            --- University Cooking App ---

                1. Download recipex
                2. Show stored recipes list
                3. Show recipe
                4. Write new recipe
                5. Find compatible recipies
    """)
    
    action = str(input("Input the respective number for the action: "))

    if action.isdigit() == False:
        print("Invalid input. Please check your input")
        continue

    action = int(action)

    if action == 1:
        print("")
        recipe = str(input("Input the name of the recipe you are searching for: ")).lower()
        parsed_array = download_recipe_data(recipe) 

    elif action == 2:
        print(recipes_dict.items())


    elif action == 3:
        recipe = str(input("Input the name of the recipe you are searching for: ")).lower()

        if recipe not in recipes_dict:
            print("Recipe not found")
            continue

        show_recipe(recipes_dict.get(recipe))

    elif action == 4:
        continue

    elif action == 5:
        find_compatibility()

    else:
        print("Invalid input. Please check your input")
        continue