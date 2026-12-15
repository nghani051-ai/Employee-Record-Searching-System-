
class Employee:
    def __init__(self, emp_id, name, department, designation, salary):
        self.emp_id = int(emp_id)
        self.name = name
        self.department = department
        self.designation = designation
        self.salary = float(salary)


class Node:
    def __init__(self, employee):
        self.employee = employee
        self.left = None
        self.right = None


class EmployeeBST:
    def __init__(self):
        self.root = None

    def insert(self, employee):
        new_node = Node(employee)

        if self.root is None:
            self.root = new_node
            return True

        current = self.root

        while True:
            if employee.emp_id == current.employee.emp_id:
                return False

            elif employee.emp_id < current.employee.emp_id:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right

    def search(self, emp_id):
        current = self.root

        while current is not None:
            if emp_id == current.employee.emp_id:
                return current.employee

            elif emp_id < current.employee.emp_id:
                current = current.left

            else:
                current = current.right

        return None

    def inorder(self):
        result = []

        def traverse(node):
            if node is not None:
                traverse(node.left)
                result.append(node.employee)
                traverse(node.right)

        traverse(self.root)
        return result

    def find_min(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current

    def delete(self, emp_id):
        self.root, deleted = self.delete_node(self.root, emp_id)
        return deleted

    def delete_node(self, node, emp_id):
        if node is None:
            return None, False

        if emp_id < node.employee.emp_id:
            node.left, deleted = self.delete_node(node.left, emp_id)
            return node, deleted

        elif emp_id > node.employee.emp_id:
            node.right, deleted = self.delete_node(node.right, emp_id)
            return node, deleted

        else:
            if node.left is None:
                return node.right, True

            elif node.right is None:
                return node.left, True

            successor = self.find_min(node.right)
            node.employee = successor.employee

            node.right, _ = self.delete_node(
                node.right, successor.employee.emp_id
            )

            return node, True


class EmployeeRecordSystem:
    def __init__(self):
        self.bst = EmployeeBST()

    def add_employee(self):
        print("\n--- Add Employee ---")

        try:
            emp_id = int(input("Employee ID: "))

            if self.bst.search(emp_id):
                print("Employee ID already exists!")
                return

            name = input("Employee Name: ")
            department = input("Department: ")
            designation = input("Designation: ")
            salary = float(input("Salary: "))

            if not name.strip() or not department.strip() or not designation.strip() or salary < 0:
                print("Please enter valid employee details.")
                return

            employee = Employee(
                emp_id, name, department, designation, salary
            )

            self.bst.insert(employee)

            print("Employee added successfully!")

        except ValueError:
            print("Invalid input!")

    def display_employees(self):
        employees = self.bst.inorder()

        if not employees:
            print("\nNo employee records found.")
            return

        print("\n--- Employee Records ---")
        print("-" * 85)

        print(
            f"{'ID':<10}{'Name':<20}"
            f"{'Department':<17}{'Designation':<18}{'Salary':>10}"
        )

        print("-" * 85)

        for emp in employees:
            print(
                f"{emp.emp_id:<10}{emp.name:<20}"
                f"{emp.department:<17}{emp.designation:<18}"
                f"{emp.salary:>10.2f}"
            )

        print("-" * 85)

    def search_using_bst(self):
        print("\n--- BST Search ---")

        try:
            emp_id = int(input("Enter Employee ID: "))

            employee = self.bst.search(emp_id)

            if employee:
                self.show_employee(employee)
                print("Search performed using BST.")

            else:
                print("Employee not found!")

        except ValueError:
            print("Enter a valid ID!")

    def search_using_binary_search(self):
        print("\n--- Binary Search ---")

        try:
            emp_id = int(input("Enter Employee ID: "))

            employees = self.bst.inorder()

            low = 0
            high = len(employees) - 1

            found = None

            while low <= high:
                mid = (low + high) // 2

                if employees[mid].emp_id == emp_id:
                    found = employees[mid]
                    break

                elif employees[mid].emp_id < emp_id:
                    low = mid + 1

                else:
                    high = mid - 1

            if found:
                self.show_employee(found)
                print("Search performed using Binary Search.")

            else:
                print("Employee not found!")

        except ValueError:
            print("Enter a valid ID!")

    def search_by_name(self):
        name = input("\nEnter Employee Name: ").strip().casefold()

        employees = self.bst.inorder()

        found = [
            emp for emp in employees
            if name in emp.name.casefold()
        ]

        if found:
            for emp in found:
                self.show_employee(emp)

        else:
            print("Employee not found!")

    def update_employee(self):
        print("\n--- Update Employee ---")

        try:
            emp_id = int(input("Enter Employee ID: "))

            employee = self.bst.search(emp_id)

            if employee is None:
                print("Employee not found!")
                return

            print("Press Enter to keep the existing value.")

            name = input(
                f"Name [{employee.name}]: "
            ).strip() or employee.name

            department = input(
                f"Department [{employee.department}]: "
            ).strip() or employee.department

            designation = input(
                f"Designation [{employee.designation}]: "
            ).strip() or employee.designation

            salary_input = input(
                f"Salary [{employee.salary}]: "
            ).strip()

            salary = (
                float(salary_input)
                if salary_input else employee.salary
            )

            if salary < 0:
                print("Salary cannot be negative!")
                return

            self.bst.delete(emp_id)

            updated_employee = Employee(
                emp_id, name, department, designation, salary
            )

            self.bst.insert(updated_employee)

            print("Employee updated successfully!")

        except ValueError:
            print("Invalid input!")

    def delete_employee(self):
        print("\n--- Delete Employee ---")

        try:
            emp_id = int(input("Enter Employee ID: "))

            if self.bst.delete(emp_id):
                print("Employee deleted successfully!")

            else:
                print("Employee not found!")

        except ValueError:
            print("Enter a valid ID!")

    def show_employee(self, emp):
        print("\n--- Employee Details ---")
        print("Employee ID :", emp.emp_id)
        print("Name        :", emp.name)
        print("Department  :", emp.department)
        print("Designation :", emp.designation)
        print("Salary      :", emp.salary)

    def run(self):
        while True:
            print("\n======================================")
            print(" EMPLOYEE RECORD SEARCHING SYSTEM")
            print("======================================")

            print("1. Add Employee")
            print("2. Display All Employees")
            print("3. Search Employee Using BST")
            print("4. Search Employee Using Binary Search")
            print("5. Search Employee By Name")
            print("6. Update Employee")
            print("7. Delete Employee")
            print("8. Exit")

            choice = input("\nEnter Your Choice: ")

            if choice == "1":
                self.add_employee()

            elif choice == "2":
                self.display_employees()

            elif choice == "3":
                self.search_using_bst()

            elif choice == "4":
                self.search_using_binary_search()

            elif choice == "5":
                self.search_by_name()

            elif choice == "6":
                self.update_employee()

            elif choice == "7":
                self.delete_employee()

            elif choice == "8":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    system = EmployeeRecordSystem()
    system.run()
