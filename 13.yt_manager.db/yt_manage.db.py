import sqlite3
conn = sqlite3.connect('youtube_videos.db')
cursor = conn.cursor()

# ''''''-> Just insert text as they are written with same spacing, entr etc
cursor.execute('''
    CREATE TABLE IF NOT EXISTS videos (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        time TEXT NOT NULL
    )
''')

def load_data():
   cursor.execute('SELECT * FROM videos')                       # Selects entire rows
   for row in cursor.fetchall():                                # fetch them
       print(row)                                               # print them

def add_video(videos):
    name = input("Enter video name : ")
    time = input("Enter video time : ")
    cursor.execute('INSERT INTO videos (name, time) VALUES (?, ?)',(name, time))            # in name and videos (?, ?) means here we pass name and time as variable
    conn.commit()

def list_videos(videos):
    cursor.execute('SELECT * FROM videos')                       # Selects entire rows
    for row in cursor.fetchall():                                # fetch them
        print(row)                                               # print them

def update_video(videos):
    index = int(input("Enter video ID : "))
    name = input("Enter video name : ")
    time = input("Enter video time : ")
    cursor.execute('UPDATE videos SET name = ?, time = ? WHERE id = ?',(name, time, index))
    conn.commit()

def delete_video(videos):
    index = int(input("Enter id of the video to delete : "))
    cursor.execute('DELETE FROM videos WHERE id = ?',(index,))
    conn.commit()

def main():
    videos = load_data()
    while True:
        print("\n Youtube Manager | choose an option \n")
        print("1. List all youtube videos ")
        print("2. Add a Youtube video ")
        print("3. Update a Youtube video details ")
        print("4. Delete a Youtube video ")
        print("5. Exit Youtube ")
        choice = input("Enter your choice\t")
        match choice:
            case '1':
                list_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid choice")

    conn.close()

if __name__ == '__main__':                      # __ = dunder
    main()