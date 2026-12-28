# Flashcards App

A simple web application for learning French vocabulary using digital flashcards.
The project was created to practice Python, Flask, HTML, CSS, and basic web application architecture.

![Flashcards_app view](screenshots/screen.jpg)

## Overview

The application allows users to create and review flashcards containing Polish and French words. Users can practice vocabulary in two directions:

* Polish → French
* French → Polish

## Screenshots

![Flashcards_app view1](screenshots/add.JPG)
![Flashcards_app view2](screenshots/delete.JPG)

## Features

* Add new flashcards
* Delete existing flashcards
* Check if a word already exists in the database
* Practice French vocabulary:

  * Polish word displayed → enter French translation
  * French word displayed → enter Polish translation
* Random flashcard selection
* Temporary learning buffers to avoid repeating already reviewed cards
* Flash messages informing the user about results

## Technologies

* **Python**
* **Flask**
* **HTML**
* **CSS**
* **JavaScript**
* **Jinja2 templates**
* **Text files for data storage**

## Project Structure

```
Fiszki/
│
├── app.py                  # Flask application and routes
├── fiszki.py               # Flashcard management logic
├── words.txt               # Flashcard storage
├── fiszki_storage.txt      # Archive of deleted flashcards 
├── templates/              # HTML templates
│   ├── index.html
│   ├── add.html
│   ├── delete.html
│   ├── check.html
│   ├── flashcards.html
│   ├── polish.html
│   └── french.html
│
├── static/                 # CSS and JavaScript files
├── .env                    # Environment variables
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/NL920/Flashcards.git
```

Move into the project directory:

```bash
cd your-repository-name
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install flask python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project folder:

```
SECRET_KEY=your_secret_key_here
```

The secret key is used by Flask to securely handle sessions.

### 5. Run the application

```bash
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

## How to Use

### Adding flashcards

1. Open the "Add" page.
2. Enter:

   * French word
   * Polish translation
3. Submit the form.

The flashcard will be saved and available during practice.

### Practicing vocabulary

Choose one of the learning modes:

* Polish → French
* French → Polish

Enter your translation and receive feedback immediately.

### Managing flashcards

The application also allows you to:

* search for existing words,
* remove flashcards,
* view available vocabulary.

## Data Storage

Currently, flashcards are stored in text files using the following format:

```
polish_word;french_word
```

Example:

```
dom;maison
pies;chien
```

This approach keeps the project simple and easy to understand.

## Future Improvements

Possible improvements planned for future versions:

* Replace text file storage with SQLite database
* Add user accounts and personal flashcard collections
* Improve mobile responsiveness
* Add automated tests

## Learning Goals

This project was created to improve skills in:

* Python programming
* Flask web development
* Working with templates and routes
* Managing application data
* Building a complete small-scale web application

## License

This project is available for educational and personal use.
