import json
from operator import index
from os import name                                                 # We use load and dump method mostly in it

# Loading data from file and saving data to file
def load_data():
    try:
        with open('youtube.txt','r') as file:
            test = json.load(file)                         # This reads the file
            print(test)                                      # Loads whole data of file youtube.txt
            print(type(test))                               # it is a list of objects
            return test
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# Saving data to file
def save_data_helper(videos):                           # After performing every function this saves the file
    with open("youtube.txt", "w") as file:
        return json.dump(videos,file)


def list_all_videos(videos):
    print("\n")
    print("********************************************************************************************************************** *")
    print("\n")
    for index,video in enumerate(videos, start=1):
        # print(f"{index}. {videos}")
        print(f"{index}. {video['name']} {video['time']}")
    print("\n")
    print("********************************************************************************************************************** *")
    print("\n")

    
def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)


def update_video(videos):
    index = int(input("Select the video number to Update"))
    if 1<= index <= len(videos):
        name = input("New video name ")
        time = input("New video time ")
        videos[index-1] = {'name':name, 'time':time}
        save_data_helper(videos)
    else:
        print("Invalid index selected")


def delete_video(videos):
    if 1<= index <= len(videos):
        list_all_videos(videos)
        index = int(input("Select the video number to delete"))
        # videos.remove(index-1)
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid index selected")


def main():
    videos = load_data()
    while True:
        print("\n Youtube Manager | choose an option ")
        print("1. List all youtube videos ")
        print("2. Add a Youtube video ")
        print("3. Update a Youtube video details ")
        print("4. Delete a Youtube video ")
        print("5. Exit Youtube ")
        choice = input("Enter your choice\t")
        # print(videos)
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break

            case _:                         # Covers every exception here
                print("Invalid Choice")

if __name__ == '__main__':                              # If where ever in entire file if function name is main then run it
    main()