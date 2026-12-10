# 🎬 TV Show Roulette

A simple Python project that recommends a random TV show based on your preferred genre.

Feeling bored and don't know what to watch? Let TV Show Roulette make the choice for you!

## ✨ Features

- **Genre Selection:** Choose your preferred TV show genre.
- **Genre Validation:** Checks whether your selected genre is available.
- **Random Recommendation:** Randomly selects a TV show from your chosen genre.
- **Show Information:** Displays the show's name, rating, and plot summary.
- **HTML Parsing:** Uses BeautifulSoup to remove HTML tags from show summaries.

## 🛠️ Technologies Used

- Python 3
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/)
- Random module (Python standard library)
- External TV show API (handled by `APICall.py`)

## 📁 Project Structure

```text
TvShowsRoulette/
│
├── APICall.py          # Fetches genres and TV show data from the API
├── ShowsRoulette.py    # Main application
├── requirements.txt    # Project dependencies
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/MAnwarXLVII/Tv-Shows-Roulette
cd TvShowsRoulette
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

Linux / macOS:

```bash
source venv/bin/activate
```

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

If you don't have a requirements file yet, install BeautifulSoup:

```bash
python3 -m pip install beautifulsoup4
```

## 🚀 Usage

Run the application:

```bash
python3 ShowsRoulette.py
```

1. Enter your preferred genre.
2. If the genre is invalid, the program displays the available genres.
3. Once a valid genre is selected, the application filters the available shows.
4. A random show is selected and its information is displayed.

## 💻 Example

```text
Please select a genre: comedy

selected genre: comedy

Name: Brooklyn Nine-Nine

⭐ Rating: 8.4

Plot:

Comedy series following the detectives of the
99th precinct of the NYPD.
```

*Example output; actual recommendations depend on the API response.*

## 📚 What I Learned

Through this project, I practiced:

- Calling APIs and working with external data.
- Working with Python dictionaries and lists.
- Using loops and conditional statements.
- Filtering data based on user input.
- Generating random selections.
- Parsing HTML using BeautifulSoup.
- Organizing Python code into separate modules.
- Managing dependencies using virtual environments.

## 🔮 Future Improvements

- [ ] Allow users to exclude genres.
- [ ] Display multiple recommendations.
- [ ] Add an option to get another random show.
- [ ] Allow users to filter shows by minimum rating.

---

**Made with Python 🐍**
