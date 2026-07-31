# 📰 News API CLI Application

A command-line news application built with Python that fetches the latest news using the NewsAPI service. Users can browse top headlines, search for news articles, filter by category, and view news from different countries.

## ✨ Features

*  View Top Headlines
*  Search news by keyword or phrase
*  Search news by category
*  View headlines from different countries
*  Optional date filters for news search
*  Optional source filtering
*  Fast and lightweight command-line interface

## 🛠️ Built With

* Python 3
* Requests Library
* NewsAPI

## 📂 Project Structure

```
news-app/
│
├── main.py
├── news_api.py
├── .gitignore
├── README.md
```

## 🚀 Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/news-app.git
```

2. Move into the project folder

```bash
cd news-app
```

3. Install the required package

```bash
pip install -r requirements.txt
```

4.  add your NewsAPI key

```
API_KEY = your api key
```

5. Run the application

```bash
python main.py
```

## 📋 Menu

```
1. Top Headlines
2. Search News
3. Category
4. Country
5. Exit
```

## 📷 Example

```
============= HOT NEWS =============

1. Top Headlines
2. Search News
3. Category
4. Country
5. Exit

Enter your choice: 1
```

## 📖 What I Learned

While building this project, I learned:

* Working with REST APIs
* Sending HTTP GET requests using Requests
* Using query parameters
* Parsing JSON responses
* Organizing code into multiple Python modules
* Basic exception handling
* Creating a command-line application

## 🔮 Future Improvements

* Add a Tkinter GUI version
* Save articles to a text or PDF file
* Search by language
* Search by author
* Bookmark favorite articles
* Add pagination for more results

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

## 📄 License

This project is available under the MIT License.
