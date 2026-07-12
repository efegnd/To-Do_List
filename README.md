# 📝 CLI Task Automation System

This project is a Python adaptation of an Object-Oriented (OOP) task management algorithm originally written in C++. It serves as a lightweight and efficient task manager running directly from the terminal.

## 🎯 Project Objective
The main goal of this project is to solidify algorithmic and Object-Oriented Programming (OOP) concepts while practicing the transition from C++'s static structure to Python's flexible syntax. Users can add tasks, set priority levels, and mark tasks as completed via a command-line interface.

## 🧠 Architecture & C++ to Python Adaptation
This codebase was inspired by traditional C++ architecture but optimized using "Pythonic" approaches:

* **Data Structures (Vectors to Lists):** Instead of C++'s strict `vector<Gorev>`, Python's dynamic lists (`[]` and `.append()`) were used for automatic memory management.
* **Instantiation (Constructors & Self):** C++'s `this->` pointer and constructor paradigms were successfully adapted to Python's `__init__` method and `self` keyword.
* **Access Modifiers:** Strict C++ constraints like `public/private` were bypassed in favor of Python's clean class hierarchy and readability.
* **Interface (CLI):** An infinite `while True` loop is implemented to ensure continuous user interaction through the terminal.

## 🚀 How to Run
Ensure you have Python installed on your machine. Open your terminal or command prompt, navigate to the project directory, and execute the following command:

python to_do_list.py
