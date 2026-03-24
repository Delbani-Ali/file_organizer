# 📂 File Organizer

A simple and efficient file organization tool built in Python that automatically sorts files into categorized folders.

---

## 🚀 Overview

I often found my Downloads folder cluttered with random files—documents, images, installers, and more. It became difficult to find anything quickly.

This tool solves that problem by scanning a directory (of your choice) and organizing files into structured folders based on their type.

---

## ✨ Features

* 📁 Automatically categorizes files into folders:

  * Documents
  * Images
  * Videos
  * Audio
  * Archives
  * Code (with subfolders by language)
  * Others

* 🔄 Handles duplicate files safely:

  * Renames files like `file(1).ext`, `file(2).ext`, etc.
  * Prevents overwriting existing files

* 🧠 Smart file detection using extensions

* 📊 Summary report after execution

---

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries:**

  * `os` (file system operations)
  * `shutil` (file moving)

---

## 📚 What I Learned

This project helped me understand:

* File systems and directory structures
* Working with file paths
* Automating real-world tasks
* Handling edge cases like duplicates
* Writing clean, structured logic

---

## 🌍 Real-World Applications

The concepts used here apply to:

* Backend development
* Systems programming
* Scripting & automation
* DevOps workflows

---

## ⚙️ How to Run

### Option 1: Run with Python

```bash
python file_organizer.py
```

Then enter a directory path, or press Enter to choose your Downloads folder automatically.

---

### Option 2: Run as Executable (.exe)

If packaged using PyInstaller:

```bash
dist/file_organizer.exe
```

---

## 📂 Example

### Before:

Downloads/

* img.png
* report.pdf
* song.mp3

### After:

Downloads/

* Images/
* Documents/
* Audio/

---

## 🧩 Project Progression

This project was built step-by-step:

* Level 1: Move files by extension
* Level 2: Create folders automatically
* Level 3: Handle duplicates
* Level 4: Add summary output

---

## 🔮 Future Improvements

* Add command-line arguments (CLI support)
* Add "dry-run" mode (preview changes)
* Build a graphical user interface (GUI)
* Real-time folder monitoring

---

## 💡 Motivation

> I wanted a tool that organizes my files automatically without me thinking about it. Something simple, reliable, and practical.

---

## 📌 Author

Built as a learning project to transition from solving problems to building real-world tools.
