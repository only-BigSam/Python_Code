import psycopg2
from psycopg2.errors import UniqueViolation
try:
    conn = psycopg2.connect(dbname="todo", user="postgres", port=5432, password="#Wgatap01", host="localhost")
    print("Connection Successful")
except:
    print("Not Successful")

cur = conn.cursor()

def create_user():
    create_user_qwery = '''
        CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        user_name VARCHAR(100) NOT NULL,
        user_mail VARCHAR(50) UNIQUE
    )'''
        
    cur.execute(create_user_qwery)
    conn.commit
create_user()

def create_task():
    create_task_qwery = '''
        CREATE TABLE IF NOT EXISTS tasks (
        id SERIAL PRIMARY KEY,
        tasks VARCHAR(100) NOT NULL,
        status VARCHAR(20) DEFAULT 'pending',
        user_id INT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )'''
    cur.execute(create_task_qwery)
    conn.commit()
create_task()

def EnterUserDetails():
    activity = True
    while activity:
        try:
            user_name = input("Enter Your Name: ")
            print()
            user_mail = input("Enter Your Mail: ")

            insert_user_details = '''
                INSERT INTO users(user_name, user_mail)
                VALUES(%s, %s);
                '''
            (user_name, user_mail)

            cur.execute(insert_user_details, (user_name, user_mail))
            conn.commit()
        except UniqueViolation:
            print()
            print("User Email Already Exists")
            print()
    return user_mail
print()


print("........................................................")
email = EnterUserDetails()


def add_task(email = email):
    select = '''
        SELECT id FROM users WHERE user_mail = %s'''
    cur.execute(select, (email,))
    fetch = cur.fetchone()
    result = fetch[0]
    task = str(input("Enter Your Task: ").strip())
    insert_task = '''
        INSERT INTO tasks(tasks, user_id)
        VALUES(%s, %s);
    '''
    cur.execute(insert_task, (task, result))
    conn.commit()
    return result


def retrieve(email = email):
    view = '''
        SELECT * FROM users WHERE user_mail = %s'''
    cur.execute(view, (email,))
    fetch = cur.fetchone()
    uid = int(fetch[0])
    if not fetch:
        print()
        print("User Not Found, Please Register!..")
        print()
    return uid
 
    
id = retrieve(email)

def view_task(id = id):
    qwery = '''
        SELECT tasks, status FROM tasks WHERE user_id = %s'''
    cur.execute(qwery, (id,))
    result = cur.fetchall()
    for task, status in result:
        print()
        print(f"{task} - {status}")
        print()

def delete(id = id):
    cur.execute('''
        SELECT t.id, t.tasks, t.status
        FROM tasks t
        JOIN users u ON t.user_id = u.id
        WHERE u.id = %s;
        ''', (id,))
    tasks = cur.fetchall()
    if not tasks:
        print("⚠ No Tasks Found For This User")
        return
    print("........Your Tasks......")
    for t in tasks:
        print(f"ID: {t[0]} | Task: {t[1]} | Status: {t[2]}")
    task_id = input("\nEnter The Id Of The Task U Want To Delete: ")
    confirm = input(f'\n Delete Task(ID) {task_id}? Y/N: ').upper()
    if confirm != "Y":
        print("Operation Cancelled❌")
        return
    cur.execute("DELETE FROM tasks WHERE id = %s;", (task_id,))
    conn.commit()
    print("✅Task Deleted...")

def mac(id = id):
    update = '''
        UPDATE tasks
        SET status = 'completed'
        WHERE user_id = %s
        '''
    cur.execute(update, (id,))
    print("Task Marked As Completed✅")

def update(id = id):
    new = input("Enter Your New Task")
    change = '''
        UPDATE tasks
        SET tasks = %s
        WHERE user_id = %s'''
    cur.execute(change, (new,id))
    update = '''
        UPDATE tasks
        SET status = 'pending'
        WHERE user_id = %s
        '''
    cur.execute(update, (id,))


    print("Task Has Been Updated Successfully♻")

def quit():
    pass


def menu():
    activity = True
    while activity:
        print("""............1....Add Task
            2....View Task
            3....Mark As Completed
            4....Delete Task
            5....Update Task
            6....Quit""")
        opt = int(input("Enter Your Choice: "))
        try:
            if opt == 1:
                add_task()
                print()
            elif opt == 2:
                view_task()
                print()
            elif opt == 3:
                mac()
                print()
            elif opt == 4:
                delete()
                print()
            elif opt == 5:
                update()
                print()
            elif opt == 6:
                activity = False
        except ValueError:
            print()
            print("Enter One Of The Given Options")


menu()


conn.close()