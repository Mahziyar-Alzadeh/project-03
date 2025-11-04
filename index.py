#================================================================== try / except
# try:
#     x =int ("a")
# except ValueError:
#     print("error just number")
#================================================================== try / multiple except
# try:
#     op_1 =10/0.0
# except ZeroDivisionError:
#     print("error/0")
# except ValueError:
#     print("error value")
# else :
#     print("okey")
#================================================================== try / except Exception as e
# try:
#     num = 5 / "a" 
# except Exception as e:
#     print("fuck",e)
#================================================================== try / except / else
# try:
#     op_2 =10/5
# except ZeroDivisionError:
#     print("error/0")
# except ValueError:
#     print("error value")
# else :
#     print("okey")
#================================================================== try / except / finally
# try:
#     op_3 =5/0
# except:
#     print("error?")
# finally:
#     print("end")
#================================================================== raise
# age=-1
# if age < 0:
#     raise ValueError("age fuke!")


# --------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------


# 
def user():
    while True:
        try:
            name = input("name: ")
            age=int(input("age:"))
              
            if name.isalpha():
               print("hi your  wlecom ",name)
            else:
               raise ValueError("Name must contian only letters")
            if 18 < age < 25 :
                print(f" age is ok {age}")
            elif age < 18:
                 print("-18 no import")
            break
        except ValueError:
            print("Error")       
user() 



# --------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------------------------------------------------

