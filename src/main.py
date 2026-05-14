import json

# {
#     "task": "Study Python",
#     "done": False
# }


def save(content):
    try:
        with open("data.json","w") as f:
            json.dump(content, f)
    except FileNotFoundError:
        print("file not found")
    
def load():
    try:
        with open("data.json") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        print("file not found")
        return []
    
    
    
def add_task():
    
def delete_task():
    
    
    
def list_tasks():
# 1. [ ] Study Python
# 2. [✓] Go gym
    
    
def mark_complete():
    input("Enter task number: ")
    
    
def menu():
    print("\n========= TO-DO APP =========")
    print("1. Add task")
    print("2. List tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ").strip()

    return choice
    
    
    
def main():
    
     while True:
         choice = menu()
         
         if choice == '1':
             add_task()
         elif choice == '2':
             list_tasks()
         elif choice == '3':
             mark_complete()
         elif choice == '4':
             delete_task()
         elif choice == '5':
             exit()
         else:
             print("wrong input , plz enter a number 1-5 ")
             
        
             
    








if __name__ == "__main__":
    main()