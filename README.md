# 📰 News Research & Archival Tool

A Python-based command-line application that fetches real-time news articles using the **NewsData.io API**, archives them locally, and provides powerful search and filtering capabilities for exploring previously collected news data.

This project was built as a hands-on learning experience to strengthen skills in **API integration, JSON data handling, file management, modular programming, and data retrieval systems**.

---

## ✨ Key Features

✅ Fetch the latest news articles based on any user-defined topic

✅ Store news data locally in structured JSON format

✅ Maintain a searchable archive of historical news records

✅ Search archived news by specific date

✅ Filter results by individual collection timestamps

✅ Export selected news entries into separate text files

✅ Handle missing files and invalid user inputs gracefully

✅ Preserve historical snapshots of news data for future reference

---

## 🛠️ Technologies Used

| Technology    | Purpose                               |
| ------------- | ------------------------------------- |
| Python        | Core programming language             |
| Requests      | API communication                     |
| JSON          | Data storage and serialization        |
| File Handling | Local data persistence                |
| Datetime      | Timestamp generation and organization |
| Python Dotenv | Secure API key management             |

---

## 📂 Project Structure

```text
.
├── news_loader.py          # Fetches and stores news data
├── search_and_transfer.py  # Search and export functionality
├── user_functions.py       # Utility functions
├── news_data.json          # Archived news database
├── news_insights.txt       # Human-readable news archive
├── README.md
├── .gitignore
└── .env
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Install Dependencies

```bash
pip install requests python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory:

```text
NEWS_API_KEY=your_api_key_here
```

> ⚠️ Never commit your `.env` file or API keys to GitHub.

---

## 📥 Fetching News Articles

Run:

```bash
python news_loader.py
```

Example:

```text
Enter the topic: technology
```

The application will:

* Retrieve the latest news articles from NewsData.io
* Save raw API data locally
* Archive article titles and descriptions
* Organize records by date and time
* Build a searchable historical database

---

## 🔍 Searching Archived News

Run:

```bash
python search_and_transfer.py
```

You can:

* Search news by date
* View all articles collected on that date
* Filter results by collection time
* Export selected news records into a separate text file

---

## 📖 Example Use Cases

* News research and analysis
* Topic monitoring and trend tracking
* Content inspiration and idea generation
* Personal news archiving
* Learning API integration and data management
* Building foundational backend development skills

---

## 🎯 Skills Demonstrated

This project showcases practical experience with:

* REST API Integration
* JSON Data Processing
* File Management
* Modular Application Design
* Error Handling
* Data Storage & Retrieval
* User Input Validation
* Working with Multi-File Python Projects

---

## 📈 Future Enhancements

Planned improvements include:

* Advanced exception handling
* Keyword-based article search
* AI-powered news summarization
* CSV and Excel export support
* SQLite database integration
* FastAPI-powered web interface
* Interactive dashboard for news exploration
* Automated scheduled news collection

---

## 📚 What I Learned

Building this project provided valuable experience in managing a larger codebase compared to smaller beginner projects. It helped me understand:

* How data flows across multiple modules
* Structuring and organizing Python applications
* Debugging complex issues independently
* Designing reusable functions
* Managing persistent data storage
* Working with real-world APIs and external services

Most importantly, it strengthened my problem-solving skills by requiring me to troubleshoot and resolve challenges throughout the development process.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is open-source and available under the **MIT License**.

---

### ⭐ If you found this project interesting, consider giving it a star on GitHub!
