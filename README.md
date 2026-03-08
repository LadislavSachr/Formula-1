# **F1 game**
## **Made by:** Ladislav Sachr
## **Description**
### **Deployed:**
WEBSITE

### **Short-summary:**
A fun website that scrapes official Formula 1 website for data and then compares players tips.

### **Used languages:**
The application runs on Python Flask with templates in HTML/CSS and a tiny bit of JavaScript.

### **File structure:**
- <ins>app.py</ins> - main file where Python Flask runs and contains all routes
- <ins>scraper.py</ins> - file that contains method for scaping Formula 1 website for data
- <ins>helper.py</ins> - file containing helper function that calculates overall tip strength of specific player
- <ins>/templates</ins> - folder containing all templates - layout.html is the main file that every other .html file extends
- <ins>/static</ins> - styling and images
- <ins>/database</ins> - contains database.db where we store information like tips, players, drivers, teams, rules; it also contains commands.sql file that stores all commands used to make the database and db_connector.py that contains functions accessing said database file
