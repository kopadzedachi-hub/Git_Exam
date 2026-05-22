# def calculate_ticket_cost(ticket_count):
#     ticket_price = 12

#     total_cost = ticket_count * ticket_price

#     if ticket_count >= 5:
#         total_cost = total_cost - 10



#     return total_cost

# test_groups = [3, 5 ,8]

# for count in test_groups:
#     total = calculate_ticket_cost(8)
#     print(f"{ticket_count} tickets will cost: ${total}"     





# def graduate_student(student_dict):
#     if student_dict["role"] == "Student":
#         student_dict["role"] = "Alumni"
#         student_dict["has_diploma"] = True
#         student_dict["discount_code"] = "ALUMNI_2026"
#         return f"congratulations! Code: {student_dict['discount_code']}"
    
#     else:
#         return "already graduated!"
    
# student_profile = {
#         "name" : "Luka",
#         "role" : "Student"
#     }
# print(graduate_student(student_profile))


# def student_scores():
#     scores = [45, 88, 92, 67, 54, 100, 32, 79, 81, 59]
#     max_score = scores[0]
#     min_score = scores[0]
#     total_sum = 0
#     students_passed = 0
#     students_failed = 0
#     added_score_list = []
    
    
#     for score in scores:
#         total_sum = total_sum + score
            
    
#         if score < min_score:
#             min_score = score
#         if score > max_score:
#             max_score = score

    
#         if score >= 51:
#                 students_passed = students_passed + 1
#         else:
#                 students_failed = students_failed + 1
#         if score < 90:
#                 score += 5
#                 added_score_list.append(score)
#         elif score > 100:
#             score = 100        
#         else:
#                 added_score_list.append(score)         
#     average_score = total_sum / len(scores)
#     return min_score,max_score, average_score, students_passed, students_failed, added_score_list
# print(student_scores())        
            
# def analyze_shop():
#     products = {
#         "Laptop": 1200,
#         "Mouse": 25,
#         "Keyboard": 45,
#         "Monitor": 300,
#         "Headphones": 85,
#         "USB-Drive": 15,
#         "Smartwatch": 220
#     }
    
#     exp_price = 1200
#     exp_name = "Laptop"
    
#     cheap_price = 1200
#     cheap_name = "Laptop"
    
#     total_sum = 0
#     sale_products = {}
#     for name, price in products.items():
#         total_sum = total_sum + price 
        
        
#         if price > exp_price:
#             exp_price = price
#             exp_name = name  
            
        
#         if price < cheap_price:
#             cheap_price = price
#             cheap_name = name  

    

    
#         if price > 100:
#             new_price = price * 0.9
#         else:
#             new_price = price
#         sale_products[name] = new_price    
#     average_sum = total_sum / len(products)
#     return products, average_sum, sale_products
# print(analyze_shop())    


# def count_words():
#     words_list = ["apple", "banana", "apple", "cherry", "banana", "apple", "apple", "cherry"]
#     words_dict = {}


#     for word in words_list:
#         if word in words_dict:

#             words_dict[word] += 1
#         else:
#             words_dict[word] = 1
#     return words_dict    
# print(count_words())            


# def manage_users(input_email, input_password):
#     users_database = [
#     {"email": "giorgi.123@gmail.com", "password": "weakpassword"},
#     {"email": "anna_green@yahoo.com", "password": "SuperSecurePass2026!"},
#     {"email": "luka.luka@gmail.com", "password": "123"},
#     {"email": "nino.k@tst.ge", "password": "NinoPassword99"},
#     {"email": "data_data@gmail.com", "password": "qwertyuiop"},
#     {"email": "sofio_s@hotmail.com", "password": "SofioSecure!"}
# ]
    
#     for user in users_database:
#         if user["email"] == input_email and user["password"] == input_password:
#             return "ავტორიზაცია წარმატებულია!"
#         elif user["email"] == input_email and user["password"] != input_password:
#             return "პაროლი არასწორია!"

    
#     return "მომხმარებელი ბაზაში ვერ მოიძებნა"
    
#     return users_database
# print(manage_users())


# def power_of(num,num_2):
#     result = 1

#     for _ in range(num_2):
#         result = result * num

#     return result
# print(power_of(5,3))

# def power_of(num,num_2):
#     result = 1

#     for _ in range(num_2):
#         result = result * num

#     return result
# print(power_of(5,3))


# def manage_users(input_email, input_password):
#     users_database = [
#     {"email": "giorgi.123@gmail.com", "password": "weakpassword"},
#     {"email": "anna_green@yahoo.com", "password": "SuperSecurePass2026!"},
#     {"email": "luka.luka@gmail.com", "password": "123"},
#     {"email": "nino.k@tst.ge", "password": "NinoPassword99"},
#     {"email": "data_data@gmail.com", "password": "qwertyuiop"},
#     {"email": "sofio_s@hotmail.com", "password": "SofioSecure!"}
# ]
    
#     for user in users_database:
#         if user["email"] == input_email and user["password"] == input_password:
#             return "ავტორიზაცია წარმატებულია!"
#         elif user["email"] == input_email and user["password"] != input_password:
#             return "პაროლი არასწორია!"

    
#     return "მომხმარებელი ბაზაში ვერ მოიძებნა"
    
#     return users_database
# print(manage_users())


# def manage_users(input_email, input_password):
#     users_database = [
#     {"email": "giorgi.123@gmail.com", "password": "weakpassword"},
#     {"email": "anna_green@yahoo.com", "password": "SuperSecurePass2026!"},
#     {"email": "luka.luka@gmail.com", "password": "123"},
#     {"email": "nino.k@tst.ge", "password": "NinoPassword99"},
#     {"email": "data_data@gmail.com", "password": "qwertyuiop"},
#     {"email": "sofio_s@hotmail.com", "password": "SofioSecure!"}
# ]
    
#     for user in users_database:
#         if user["email"] == input_email and user["password"] == input_password:
#             return "ავტორიზაცია წარმატებულია!"
#         elif user["email"] == input_email and user["password"] != input_password:
#             return "პაროლი არასწორია!"

    
#     return "მომხმარებელი ბაზაში ვერ მოიძებნა"
    
#     return users_database
# print(manage_users())