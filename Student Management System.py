while True:
      print('\n==== Student Management System ====\n')
      print('1. Add Student ')
      print('2. Show Students ')
      print('3. Search Student ')
      print('4. Exit')

      option = int(input("Enter Your Option : (1-4)  "))

      if option == 1 :
          name = input("Enter Student's Name  ")
          age = input("Enter Student's age  ")
          grade = input("Enter Student's Grade  ")
          print("Student Added Successfully")


          with open('students.txt' , 'a') as file:
                file.write(f"{name} , {age} , {grade}")
                
           


      elif option == 2 :
         print('==== Students ====')
         file = open('students.txt' , 'r')
         for i in file:
              print(i.split(' , '))
              
      
      elif option == 3 :
           sname = input("Enter Student's Name ")
           file = open('students.txt' , 'r')
           found = False
           for i in file:
                parts = i.split(' , ')
                namefile = parts[0]
                if sname == namefile:
                     print("Found : " , parts)
                     found = True
           if not found:
               print("Not Found")
               

      elif option == 4:
           print("Exiting Program... ")
           break
                

                
                
           



