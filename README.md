# 🧭 Amrita Campus Pathfinder – AI Based Navigation System

An intelligent campus navigation system built using Artificial Intelligence concepts and the A* search algorithm to find the shortest walking path between buildings on a real campus map.

This project was developed as part of the **22AIE201 – Fundamentals of AI** course FA1 project.

---

## 👨‍🎓 Team Details

Team: C-6  
Project Title: **MAPIFY – Intelligent Campus Path Finding System**

Members:
- Aparna A (CB.SC.U4AIE24206)
- Jenishaa Bharathi M (CB.SC.U4AIE24221)
- Police Aryan (CB.SC.U4AIE24241)
- Pooja N (CB.SC.U4AIE24242)

---

## 🎯 Project Objective

To build an **AI-based intelligent agent** that:
- Understands the campus environment
- Finds the **shortest optimal walking path**
- Supports real-world constraints
- Displays the route visually on the campus map

---

## 🧠 AI Concepts Used

- Rational Intelligent Agents  
- A* Search Algorithm (Heuristic Search)  
- Euclidean Distance Heuristic  
- Constraint Satisfaction (blocked paths, accessibility)  
- Knowledge-Based Agents  
- Graph-Based Environment Modeling  

---

## 🗺️ How the System Works

1. The campus is converted into a **graph**
2. Each building is stored as a **node with coordinates**
3. Nearby buildings are **auto-connected**
4. A* algorithm computes the **shortest path**
5. The result is:
   - Displayed as building sequence
   - Visualized on the real campus map

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Matplotlib
- Pillow (PIL)
- A* Pathfinding Algorithm

---
## 📁 Project Structure

```
Amrita-Campus-Pathfinder-AI/
│
├── app/
│   ├── campus_pathfinder.py
│   └── campus_pathfinder_app.py
│
├── data/
│   └── building_coords.txt
│
├── assets/
│   └── campus_map_base.png
│
├── utils/
│   └── get_coords.py
│
├── report/
│   └── REPORT.pdf
│
├── requirements.txt
└── README.md
```
## ▶️ How to Run the Project

### 1️⃣ Install Required Libraries
pip install -r requirements.txt

---

### 2️⃣ Run Console Version
cd app
python campus_pathfinder.py


---

### 3️⃣ Run Web Application (Streamlit)
cd app
streamlit run campus_pathfinder_app.py


---

## ✅ Features

- Shortest path calculation using A*
- Real campus map visualization
- Automatic graph creation
- Interactive web interface
- Scalable for more buildings
- Real-time path plotting

---

## 📄 Project Report

The full project report is available inside:

report/REPORT.pdf


---

## 🚀 Future Enhancements

- Wheelchair accessibility mode
- Multi-agent navigation
- Mobile app version
- Live obstacle detection
- Indoor navigation support

---

## 📜 License

This project is developed for academic purposes under the Fundamentals of AI course.
