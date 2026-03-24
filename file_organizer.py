import os
import shutil


def fileOrganizer():
    # Take the directory from user, the user can press just enter and we use Download directory automatically
    directory = input(
        "Enter the directory path (Press Enter to use Downloads): ")
    if directory=="":
        directory = os.path.join(os.path.expanduser("~"), "Downloads")

    # Check if directory entered exists
    if os.path.exists(directory) and os.path.isdir(directory):
        print(f"Found directory {directory}!")
    else:
        print("Directory does not exist.")
        return

    file_counter = 0
    doc_counter = 0
    img_counter = 0
    vid_counter = 0
    aud_counter = 0
    arch_counter = 0
    code_counter = 0
    oth_counter = 0

    # Traverse through files
    for file in os.listdir(directory):
        ext = os.path.splitext(file)[-1].lower()

        # If the file in hand is actually a folder, do not sort it and move to another file
        if not os.path.isfile(os.path.join(directory, file)):
            continue

        file_counter += 1

        match ext:
            case ".pdf" | ".docx" | ".ppt" | ".xlsx" | ".txt":
                target_path = os.path.join(directory, "documents")
                doc_counter += 1

            case ".jpg" | ".jpeg" | ".png":
                target_path = os.path.join(directory, "images")
                img_counter += 1

            case ".mp4":
                target_path = os.path.join(directory, "videos")
                vid_counter += 1

            case ".mp3":
                target_path = os.path.join(directory, "audios")
                aud_counter += 1

            case ".zip" | ".rar" | ".7z":
                target_path = os.path.join(directory, "archives")
                arch_counter += 1

            case ".html" | ".htm" | ".css" | ".js" | ".py" | ".java" | ".json" | ".csv" | ".xml" | ".exe" | ".cpp":
                target_path = os.path.join(directory, "codes")
                code_counter += 1

            case _:
                target_path = os.path.join(directory, "others")
                oth_counter += 1

        os.makedirs(target_path, exist_ok=True)

        # If the file is a code type the file_path leads to ../codes/{extention type}
        if not target_path.endswith("codes"):
            file_path = os.path.join(target_path, file)
        else:
            code_path = os.path.join(target_path, ext[1:])
            os.makedirs(code_path, exist_ok=True)
            file_path = os.path.join(code_path, file)

        name, extension = os.path.splitext(file)

        counter = 1

        new_path = file_path
        # Handling duplicates
        while os.path.exists(new_path):
            new_name = f"{name}({counter}){extension}"
            new_path = os.path.join(os.path.dirname(file_path), new_name)
            counter += 1
        shutil.move(os.path.join(directory, file), new_path)

    print(f"""Moved {file_counter} files:
    - {doc_counter} Documents
    - {img_counter} Images
    - {vid_counter} Videos
    - {aud_counter} Audios
    - {arch_counter} Archives
    - {code_counter} Codes
    - {oth_counter} Others """)


if __name__ == "__main__":
    fileOrganizer()
