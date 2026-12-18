from mysql import connector


class DbConnect:
    def get_connection(self):
        try:
            self.connection = connector.connect(host = 'localhost',user = 'root', password = 'password' , database = 'py_test')
            return self.connection
        except connector.Error as e:
            print(e)


class EmpManagement(DbConnect):
    def __init__(self):
        self.connector = super().get_connection()
    def get(self):
        try:
            query = 'select * from employee'
            self.cursor = self.connector.cursor()
            self.cursor.execute(query)
            result = self.cursor.fetchall()
            for i in result:
                print(i)
            self.cursor.close()
        except Exception as e:
            print(e)

    def post(self,**kwargs):
        try:
            query = 'insert into employee values(%s,%s,%s,%s,%s)'
            values = [i for i  in kwargs.values() ]
            self.cursor = self.connector.cursor()
            self.cursor.execute(query,values)
            self.connection.commit()
            self.cursor.close()
            print('user added')
        except Exception as e:
            print(e)

    def retrieve(self,id):
        try:
            query = 'select * from employee where employee_id = %s'
            self.cursor = self.connector.cursor()
            self.cursor.execute(query,(id,))
            result = self.cursor.fetchone()
            print(result)
            self.cursor.close()
        except Exception as e:
            print(e)
        

    def update(self,**kwargs):
        try: 
            self.cursor = self.connector.cursor()
            self.cursor.execute('select * from employee where employee_id = %s ',(kwargs['id'],))
            if self.cursor.fetchone():           
                placeholder = ''
                id= kwargs['id']
                del kwargs['id']
                for i in kwargs.keys():
                    placeholder += i+'= %s, '
                placeholder = placeholder.rstrip(', ')
                values = [i for i in kwargs.values() if i]
                values.append(id)
                query = f'update employee set {placeholder} where employee_id =%s'
                self.cursor.execute(query,values)
                self.connector.commit()
                self.cursor.close()
                print('1 record updated')
            else:
                print('no matching record')
        except Exception as e:
            print(e)

    def delete(self,id):
        try:
            self.cursor = self.connector.cursor()
            self.cursor.execute('select * from employee where employee_id = %s ',(id,))
            if self.cursor.fetchone():
                query = 'delete from employee where employee_id =%s'
                self.cursor = self.connector.cursor()
                self.cursor.execute(query,(id,))
                self.connector.commit()
                self.cursor.close()
                print('user deleted ')
            else:
                print('no matching records')
        except Exception as e:
            print(e)

    def salary_filter(self,salary):
            try:
                query = 'select * from employee where salary > %s'
                self.cursor = self.connector.cursor()
                self.cursor.execute(query,(salary,))
                result = self.cursor.fetchall()
                if result:
                    print(result)
                else:
                    print('no records')
                self.cursor.close()
            except Exception as e:
                print(e)

    def employee_count(self):
        try:
            self.cursor = self.connector.cursor()
            query = 'select department , count(*) from employee group by department'
            self.cursor.execute(query)
            result = self.cursor.fetchall()
            print(result)
            self.cursor.close()
        except Exception as e:
            print(e)

    def second_highest_salary(self):
        try:
            query = 'select employee_id,name,salary from employee order by salary desc limit 2 '
            self.cursor = self.connector.cursor()
            self.cursor.execute(query)
            result = self.cursor.fetchall()
            if len(result) >1:
                print(result[1])
            else:
                print(result[0])
            self.cursor.close()
        except Exception as e:
            print(e)


d= DbConnect()
d.get_connection()


e1 = EmpManagement()
# e1.post(employee_id=3,name='John',age=23,department='HR',salary=65000.00)

# e1.get()

# e1.retrieve(id=1)

# e1.update(id=1,name='sreerag',salary=40000)

# e1.delete(id=1)

# e1.salary_filter(salary=50000)

# e1.employee_count()

e1.second_highest_salary()
print('--------Employee Management-------------')
print('1. for adding new employee\n' \
'2. Get all employee details\n' \
'3. Get employee using id\n'\
'4.update employee using id\n' \
'5.delete employee using id\n' \
'6.salary above 50000\n' \
'7.Count employee using department \n' \
'8.Employee with second highest salary\n' \
'0. for Exit')
while True:

    print('select an option')
    choice = int(input())
    if choice == 1:
        id = int(input("enter id"))
        name = input("Enter name")
        age= int(input("enter age"))
        dept = input('Enter department')
        salary = float(input("Enter salary"))
        e1.post(employee_id=id,name=name,age=age,department=dept,salary=salary)
    elif choice == 2:
        e1.get()
    elif choice == 3:
        id = int(input("Enter id for searching"))
        e1.retrieve(id=1)
    elif choice == 4:
        id = int(input("Enter id for updating"))
        e1.update(id=id,name='sreerag',salary=40000,age=23)
    elif choice ==5:
        id = int(input("Enter id for deleting"))
        e1.delete(id=id)
    elif choice == 6:
        e1.salary_filter(salary=50000)
    elif choice == 7:
        e1.employee_count()
    elif choice == 8:
        e1.second_highest_salary()
    elif choice == 0:
        break
    else:
        print('enter valid choice')
else:
    e1.connector.close()

