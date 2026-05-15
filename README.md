# SmartSpend - Expense Tracker with Analytics

SmartSpend is a Python-based Expense Tracker application that helps users manage and analyze their daily expenses efficiently. The project includes a modern dark-themed GUI, SQLite database integration, and pie chart analytics for visualizing spending habits.

This project was built using Python, Tkinter, SQLite, and Matplotlib.

---

## Features

- Add new expenses
- Delete expenses
- View all saved expenses
- Category-based expense tracking
- Real-time total spending calculation
- Pie chart analytics for expense visualization
- SQLite database integration
- Dark-themed desktop interface

---

## Technologies Used

- Python
- Tkinter
- SQLite3
- Matplotlib

---

## Project Structure

```txt
ExpenseTracker/
│
├── main.py
├── database.py
├── tracker.db
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/SmartSpend.git
```

### 2. Open the Project Folder

```bash
cd SmartSpend
```

### 3. Install Required Libraries

```bash
pip install matplotlib
```

---

## Run the Project

### First create the database

```bash
python database.py
```

### Then run the application

```bash
python main.py
```

---

## Screenshots

### Main Dashboard

Add your screenshot here.

```md
![Dashboard](screenshot.png)
```

### Expense Analytics

Add your analytics chart screenshot here.

```md
![Analytics](analytics.png)
```

---

## How It Works

Users can enter:
- Expense title
- Amount
- Category
- Date

The data is stored permanently using SQLite database. The application also generates a pie chart that shows category-wise spending distribution.

---

## Future Improvements

- Monthly expense reports
- Export data to Excel/CSV
- User authentication system
- AI-based spending suggestions
- Cloud synchronization
- Advanced filtering and search

---

## Learning Outcomes

This project helped in understanding:
- GUI development using Tkinter
- Database handling with SQLite
- CRUD operations
- Data visualization using Matplotlib
- Python application structure

---

## Author

Developed by Dhairya

---

## License

This project is open-source and available under the MIT License.
