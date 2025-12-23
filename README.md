# Student Feedback Survey Analysis

📌 **Project Overview**

This project is a simple web-based application that allows teachers to analyze student feedback data. The teacher uploads a CSV file containing student ratings, and the system generates visual charts and a summary to help understand overall student satisfaction.

The application is built using Python, Pandas, Matplotlib, and Gradio.

---

🎯 **Objectives**

- Allow teachers to upload a CSV file containing student feedback
- Validate the uploaded data format
- Generate visual analysis using charts
- Display a summary of feedback results through a web interface

---

🛠️ **Technologies Used**

- **Python 3**
- **Pandas** – for data processing
- **Matplotlib** – for data visualization
- **Gradio** – for creating the web-based user interface

---

📁 **Project Structure**

```
Student-Feedback-Survey-Analysis/
│
├── data/                      # Optional: sample CSV files
│   └── student_feedback.csv
│
├── src/                       # Optional: helper modules
│   ├── load_data.py           # CSV loading and validation
│   ├── visualization.py       # Chart generation
│   └── analysis.py            # Main file for Gradio UI (if used in src)
│
├── output/                    # Generated charts and images
│
├── load_data.py               # CSV loading and validation (top-level)
├── visualization.py           # Chart generation (top-level)
├── analysis.py                # Main file with Gradio UI (top-level)
│
├── requirements.txt
└── README.md
```

> Note: The structure above reflects common layouts — your project may have the main scripts at the repository root (e.g., `analysis.py`) or inside `src/`. Adjust commands below accordingly.

---

📄 **CSV File Format**

The uploaded CSV file must contain the following columns:

`Student_ID, Teaching, Content, Interaction, Overall`

- Rating values must be between **1 and 5**
- Each row represents one student’s feedback

---

▶ **How to Run the Project**

1. Install required libraries

```bash
pip install pandas matplotlib gradio
```

2. Run the application

```bash
python analysis.py
# or, if the app is inside src:
# python src/analysis.py
```

3. Open the web app

After running the command, open the URL shown in the terminal (for example):

```
http://127.0.0.1:7860
```

---

📊 **Features**

- CSV file upload through web UI
- Automatic data validation
- Histogram of overall ratings
- Pie chart showing rating distribution
- Bar chart of average scores per category
- Summary showing total students and average rating

---

🎓 **Use Case**

This project can be used by teachers or institutions to quickly analyze student feedback and identify areas that need improvement.

---

✅ **Conclusion**

The Student Feedback Survey Analysis project demonstrates the use of Python for real-world data analysis combined with a simple and interactive web interface. It is easy to use, beginner-friendly, and suitable for academic evaluation.

