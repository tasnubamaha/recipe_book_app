import json
import os

FILE_NAME = "recipes.json"

# Load recipes from file
def load_recipes():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

# Save recipes to file
def save_recipes(recipes):
    with open(FILE_NAME, "w") as file:
        json.dump(recipes, file, indent=4)

# Add a new recipe
def add_recipe(recipes):
    name = input("Enter recipe name: ").strip()

    if name in recipes:
        print("Recipe already exists!")
        return

    ingredients = input("Enter ingredients (comma separated): ").split(",")
    steps = input("Enter steps: ")

    recipes[name] = {
        "ingredients": [i.strip() for i in ingredients],
        "steps": steps
    }

    save_recipes(recipes)
    print("✅ Recipe added successfully!")

# View all recipes
def view_recipes(recipes):
    if not recipes:
        print("No recipes found.")
        return

    for name, details in recipes.items():
        print(f"\n🍽 {name}")
        print("Ingredients:")
        for i in details["ingredients"]:
            print(f" - {i}")
        print("Steps:")
        print(details["steps"])

# Search recipe
def search_recipe(recipes):
    name = input("Enter recipe name to search: ").strip()

    if name in recipes:
        details = recipes[name]
        print(f"\n🍽 {name}")
        print("Ingredients:")
        for i in details["ingredients"]:
            print(f" - {i}")
        print("Steps:")
        print(details["steps"])
    else:
        print("❌ Recipe not found.")

# Delete recipe
def delete_recipe(recipes):
    name = input("Enter recipe name to delete: ").strip()

    if name in recipes:
        del recipes[name]
        save_recipes(recipes)
        print("🗑 Recipe deleted.")
    else:
        print("❌ Recipe not found.")

# Main menu
def main():
    recipes = load_recipes()

    while True:
        print("\n=== Recipe Book App ===")
        print("1. Add Recipe")
        print("2. View Recipes")
        print("3. Search Recipe")
        print("4. Delete Recipe")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_recipe(recipes)
        elif choice == "2":
            view_recipes(recipes)
        elif choice == "3":
            search_recipe(recipes)
        elif choice == "4":
            delete_recipe(recipes)
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
