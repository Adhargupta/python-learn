from pymongo import MongoClient
from bson import ObjectId

client = MongoClient('mongodb+srv://Adhar:adhar921@cluster0.uohk9g3.mongodb.net')

db = client["pyhton"]
video_collection = db["videos"]


def list_videos():
    videos = video_collection.find()

    for video in videos:
        print(
            f"ID: {video['_id']} | "
            f"Video: {video['video']} | "
            f"Duration: {video['time']}"
        )


def add_video(vid_name, vid_duration):
    video_collection.insert_one({
        "video": vid_name,
        "time": vid_duration
    })

    print("Video added successfully!")


def update_video(index, vid_name, vid_duration):
    result = video_collection.find_one_and_update(
        {"_id": ObjectId(index)},
        {
            "$set": {
                "video": vid_name,
                "time": vid_duration
            }
        }
    )

    if result:
        print("Video updated successfully!")
    else:
        print("Video not found!")


def delete_video(index):
    result = video_collection.find_one_and_delete(
        {"_id": ObjectId(index)}
    )

    if result:
        print("Video deleted successfully!")
    else:
        print("Video not found!")


def main():

    while True:

        print("\nYoutube Manager | Choose an option\n")

        print("1. List all YouTube videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video")
        print("4. Delete a YouTube video")
        print("5. Exit YouTube")

        user_input = input("Enter task number to perform: ")

        match user_input:

            case "1":
                list_videos()

            case "2":
                vid_name = input("Enter video name: ")
                vid_duration = input("Enter video duration: ")

                add_video(vid_name, vid_duration)

            case "3":
                index = input("Enter video ID to update: ")

                vid_name = input("Enter new name: ")
                vid_duration = input("Enter new duration: ")

                update_video(
                    index,
                    vid_name,
                    vid_duration
                )

            case "4":
                index = input("Enter video ID to delete: ")

                delete_video(index)

            case "5":
                print("Exiting YouTube Manager...")
                break

            case _:
                print("Invalid choice!")


if __name__ == "__main__":
    main()