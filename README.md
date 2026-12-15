
# Employee Record Searching System

## 1. Project Overview

The Employee Record Searching System is a Python-based Data Structures and Algorithms (DSA) project developed to manage and search employee records efficiently.

The project uses a **Binary Search Tree (BST)** to store employee records based on their unique Employee ID. It also implements **Binary Search** to search employee records from a sorted list.

The system provides basic employee management operations such as adding, searching, displaying, updating and deleting employee records.

## 2. Objectives

- To understand and implement Binary Search Tree.
- To implement searching using BST.
- To implement Binary Search on sorted employee records.
- To understand insertion and deletion operations in BST.
- To perform inorder traversal of a binary tree.
- To apply Data Structures and Algorithms to a real-world problem.

## 3. Technologies Used

- Programming Language: Python
- Concepts: Data Structures and Algorithms
- Data Structure: Binary Search Tree
- Searching Algorithms: BST Search and Binary Search
- Programming Approach: Object-Oriented Programming (OOP)
- IDE: Visual Studio Code

## 4. DSA Concepts Used

| Concept | Application |
|---|---|
| Binary Search Tree | Stores employee records using Employee ID as the key |
| Insertion | Adds new employee records to the BST |
| BST Searching | Searches employee records by traversing tree nodes |
| Binary Search | Searches employee records in a sorted list |
| Inorder Traversal | Displays employee records in ascending order of ID |
| Deletion | Removes employee records from the BST |
| Updating | Modifies existing employee information |

## 5. Features

1. Add Employee: Adds a new employee with ID, name, department, designation and salary.
2. Display Employees: Displays all employee records in ascending order of Employee ID.
3. Search Using BST: Finds an employee by traversing the Binary Search Tree.
4. Search Using Binary Search: Finds an employee using the Binary Search algorithm.
5. Search By Name: Searches employees using their names.
6. Update Employee: Modifies the details of an existing employee.
7. Delete Employee: Removes an employee record from the BST.

## 6. How Binary Search Tree Works

In this project, Employee ID is used as the key.

- If a new Employee ID is smaller than the current node, it is inserted into the left subtree.
- If a new Employee ID is greater than the current node, it is inserted into the right subtree.
- Duplicate Employee IDs are not allowed.

Example:

```text
          105
         /   \
       102    110
      /         \
    101         115
```

The BST allows employee records to be searched by comparing IDs and moving left or right.

## 7. How Binary Search Works

Binary Search works on a sorted list.

Steps:

1. Find the middle element of the list.
2. Compare its Employee ID with the required ID.
3. If both IDs match, the employee is found.
4. If the required ID is smaller, search the left half.
5. If the required ID is greater, search the right half.
6. Repeat until the employee is found or the search range becomes empty.

In this project, inorder traversal of the BST generates the sorted employee list before Binary Search is performed.

## 8. Time Complexity Analysis

Let n represent the total number of employees.

| Operation | Average Case | Worst Case |
|---|---|---|
| BST Insertion | O(log n) | O(n) |
| BST Searching | O(log n) | O(n) |
| BST Deletion | O(log n) | O(n) |
| Inorder Traversal | O(n) | O(n) |
| Binary Search | O(log n) | O(log n) |

**Note:** Binary Search itself takes O(log n) time. However, generating the sorted list using inorder traversal takes O(n). Therefore, the complete Binary Search operation in this implementation takes O(n).

## 9. Project Structure

```text
Employee Record Searching System/
│
├── main.py
│
└── README.md
```

## 10. How to Run the Project

1. Install Python 3 on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Execute the following command:

```bash
python main.py
```

5. Select the required option from the menu.
6. Enter employee details and perform the desired operation.

## 11. Limitations

- Employee records are stored in memory only.
- Records are lost when the program is closed.
- The BST is not self-balancing, so its performance can decrease if it becomes skewed.
- The Binary Search operation generates a sorted list before searching.

## 12. Future Scope

- Add a graphical user interface using Tkinter.
- Implement AVL Tree for automatic balancing.
- Add permanent data storage using a database.
- Add employee filtering based on department.
- Generate employee reports.

## 13. Conclusion

The Employee Record Searching System demonstrates the practical implementation of important Data Structures and Algorithms concepts using Python.

It explains how Binary Search Trees can be used to store and search employee records and how Binary Search can efficiently find records in sorted data.

This project helps develop an understanding of tree structures, searching algorithms, insertion, deletion and traversal operations.

---

**Project Name:** Employee Record Searching System

**Language:** Python

**Domain:** Data Structures and Algorithms (DSA)

**Main Concepts:** Binary Search Tree and Binary Search
