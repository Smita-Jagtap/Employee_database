import pandas as pd
from logger_config import logger


class EmployeeManager:

    def __init__(self, file_path):
        try:
            self.file_path = file_path
            self.data = pd.read_csv(file_path)
            logger.info("Employee data loaded successfully")
        except Exception as e:
            logger.error(f"Error loading file: {e}")
            print("Error loading employee data")

    def show_all(self):
        print("\nAll Employees")
        print(self.data)

    def search_employee(self, name):
        try:
            result = self.data[self.data["Name"].str.lower() == name.lower()]

            if result.empty:
                print("Employee not found")
            else:
                print(result)

        except Exception as e:
            logger.error(f"Search error: {e}")
            print("Error searching employee")

    def filter_department(self, dept):

        try:
            result = self.data[self.data["Department"].str.lower() == dept.lower()]

            if result.empty:
                print("No employees found")
            else:
                print(result)

        except Exception as e:
            logger.error(f"Department filter error: {e}")
            print("Error filtering department")

    def filter_id(self, id):
        try:
            result = self.data[self.data["ID"].astype(int) == int(id)]

            if result.empty:
                print("No id found")
            else:
                print(result)

        except Exception as e:
            logger.error(f"ID filter error: {e}")
            print("Error filtering id")

    def delete_details(self, id):
        try:
            cid = str(id).strip()

            if "ID" not in self.data.columns:
                print("ID column missing in CSV")
                return
            self.data["ID"] = self.data["ID"].astype(str).str.strip()

            if cid not in self.data["ID"].values:
                print("No id found")
                return
            self.data = self.data[self.data["ID"] != cid].reset_index(drop=True)
            self.data.to_csv(self.file_path, index=False)
            logger.info("ID deleted successfully")



        except Exception as e:
            logger.error(f"ID filter error: {e}")
            print("Error filtering id")


    def add_employee(self, emp_id, name, dept, salary):

        try:
            new_employee = {
                "ID": emp_id,
                "Name": name,
                "Department": dept,
                "Salary": salary
            }

            self.data = pd.concat([self.data, pd.DataFrame([new_employee])], ignore_index=True)
            self.data.to_csv(self.file_path, index=False)

            print("Employee added successfully")
            logger.info("New employee added")

        except Exception as e:
            logger.error(f"Error adding employee: {e}")
            print("Error adding employee")
