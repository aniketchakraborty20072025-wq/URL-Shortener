# 🔗 Python URL Shortener

A simple Python project that converts long URLs into short unique codes and tracks basic URL usage.

## ❓ Problem Solved

Long URLs can be difficult to share, remember, and manage.

This project creates a short code for a long URL and stores the URL information for future use.

## 💡 Benefits

- Makes long URLs easier to manage
- Generates unique short codes
- Tracks URL clicks
- Stores creation and last-accessed time
- Saves data permanently
- Helps practice real-world Python programming

## ✨ Features

- Shorten URLs
- Generate unique 6-character codes
- Track clicks
- View URL analytics
- List all URLs
- Delete URLs
- View statistics

## 🖥️ How It Works

The application runs in the terminal.

You choose an option from the menu:

```text
1. Shorten URL
2. Open URL
3. View URL Analytics
4. List All URLs
5. Delete URL
6. Show Statistics
7. Exit
```

After you choose an option, the result is displayed directly in the terminal.

The URL information and analytics are also stored in `data.json`.

For example:

```text
Original URL: https://github.com
Short Code: aB72xK
Clicks: 0
Created At: 2026-12-02 03:20:15
```

The same information is saved in `data.json`, so it is available when you run the program again.

## 🛠️ Technologies

- Python 3
- JSON
- Random
- String
- Datetime

No external libraries are required.

## 📁 Folder Structure

```text
python-url-shortener/
│
├── main.py
│   └── Main Python program
│
├── data.json
│   └── Stores URLs and analytics data
│
└── README.md
    └── Project documentation
```

## 📥 Clone the Repository

```bash
git clone https://github.com/aniketchakraborty20072025-wq/python-url-shortener.git
cd python-url-shortener
```

## ▶️ Run the Project

```bash
python main.py
```

## 🧠 What I Learned

- Python functions
- Dictionaries
- JSON
- File handling
- CRUD operations
- Random code generation
- Date and time
- Basic analytics

## 🚀 Future Improvements

- SQLite database
- FastAPI backend
- Real URL redirection
- Web frontend
- User authentication
- Advanced analytics

## ⚠️ Note

This is a **CLI-based project**, so the user interacts with the application through the terminal. The current version does not perform real browser-based URL redirection.

## 👨‍💻 Author

**Aniket Chakraborty**
