#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("hello nomaan")


# In[2]:


print(1+8)


# In[4]:


print(30-13)


# In[5]:


print(((1+9)*(30-13)/9)**9)


# In[7]:


# multiply by 3*3
print(3*3)


# In[9]:


test_var=13+4
print(test_var)


# In[10]:


# Set the value of a new variable to 3
my_var = 3
# Print the value assigned to my_var
print(my_var)

# Change the value of the variable to 100
my_var = 100

# Print the new value assigned to my_var
print(my_var)


# In[11]:


print(my_var)
print(test_var)


# In[12]:


# Increase the value by 3
my_var = my_var + 3

# Print the value assigned to my_var
print(my_var)


# In[13]:


# Create variables
num_years = 4
days_per_year = 365 
hours_per_day = 24
mins_per_hour = 60
secs_per_min = 60
# Calculate number of seconds in four years
total_secs = secs_per_min * mins_per_hour * hours_per_day * days_per_year * num_years
print(total_secs)


# In[14]:


# Update to include leap years
days_per_year = 365.25

# Calculate number of seconds in four years
total_secs = secs_per_min * mins_per_hour * hours_per_day * days_per_year * num_years
print(total_secs)


# In[16]:


print(hours_per_day)



# In[17]:


# Define the function
def add_three(input_var):
    output_var = input_var + 3
    return output_var


# In[18]:


# Run the function with 10 as input
new_number = add_three(10)

# Check that the value is 13, as expected
print(new_number)


# In[1]:


def get_pay(num_hours):
    #pre-tax-pay,based on receiving $15|hour
    pay_pretax = num_hours * 15
    # After-tax pay, based on being in 12% tax bracket
    pay_aftertax = pay_pretax * (1 - .12)
    return pay_aftertax
    


# In[2]:


#calculate pay based on working 40 hours
pay_fulltime = get_pay(40)
print(pay_fulltime)


# In[3]:


pay_parttime= get_pay(32)
print(pay_parttime)


# In[4]:


def get_pay_with_more_inputs(num_hours, hourly_wage, tax_bracket):
    # Pre-tax pay
    pay_pretax= num_hours* hourly_wage
    # After-tax pay
    pay_aftertax= pay_pretax* (1 - tax_bracket)
    return pay_aftertax


# In[5]:


higher_pay_aftertax = get_pay_with_more_inputs(40, 24, .22)
print(higher_pay_aftertax)


# In[6]:


same_pay_fulltime = get_pay_with_more_inputs(40, 15, .12)
print(same_pay_fulltime)


# In[7]:


# Define the function with no arguments and with no return
def print_hello():
    print("Hello, nomaan!")
    print("Good Night!")
    
# Call the function
print_hello()


# In[8]:


x = 17
print(x)
print(type(x))


# In[9]:


nomaan = 0.9
print(nomaan)
print(type(nomaan))


# In[11]:


nomaan = '9 + n'
print(nomaan)
print(type(nomaan))


# In[14]:


nomaan = False
print(nomaan)
print(type(nomaan))


# In[16]:


print("Nomaan")


# In[17]:


newest_string = "abc" * 3
print(newest_string)
print(type(newest_string))


# In[25]:


will_not_work = "abc" * 5
print(will_not_work)
print(type(will_not_work))


# In[1]:


print (2>3)


# In[4]:


var_one = 3
var_two = 5

print(var_one<3)
print(var_two>=var_one)


# In[5]:


x = [1, 2, 3, 4, 5]
print(x)
print(type(x))


# In[6]:


y = {1, 2, 3, 4, 5}
print(y)
print(type(y))


# In[13]:


var_one = "Yasir"
var_two = "Nomaan"
print(var_one)
print(type(var_one))
print(var_two)
print(type(var_two))


# In[21]:


var_three = "Abdul " * 3


# In[22]:


print(var_three)


# In[27]:


#fuction in python

#create fuction

def greetings():
    print("Welcome to the python with nomaan!")
    
    
#call fuction (use fuction)
greetings()




# In[28]:


def add2numbers(a,b):
    output = a + b
    print("The addition of two given number is:", output)


# In[29]:


add2numbers(2,9)


# In[30]:


def add3numbers (a,b,c):
    output = a+b+c
    print("the addition of three given number is:",output)


# In[33]:


add3numbers(5,5,7)


# In[34]:


def add2num(a,b):
    return a+b


# In[35]:


sum2num = add2num(11,6)
print(sum2num)


# In[36]:


def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/13)+17
    return fahrenheit


# In[37]:


temp_f = celsius_to_fahrenheit(17)
print(temp_f)


# In[42]:


# pass statement
def top_right_cta_button_type():
    pass
print("nomaan!")


# In[1]:


temperature = 36
if temperature > 35:
    print("It's Warm!")
    print("Drink Water")
elif temperature > 20:
    print("It's Nice!")
else:
    print("It's Cold!")
print("Thank You!")


# In[2]:


age = 18
if age >= 18:
    message = "You are eligible!"
else:
    message = "You are not eligible!"
print(message)
print("Thank You!")


# In[3]:


high_income = False
good_credit = True

if high_income and good_credit:
    print("You are eligible!")
else:
    print("You are not eligible!")
print("Thank You!")


# In[4]:


high_income = False
good_credit = True

if high_income or good_credit:
    print("You are eligible!")
else:
    print("You are not eligible!")
print("Thank You!")


# In[5]:


student = True

if not student:
    print("You are eligible!")
else:
    print("You are not eligible!")
print("Thank You!")


# In[6]:


high_income = True
good_credit = False
student = True

if high_income and not student or good_credit and not student:
    print("You are eligible!")
else:
    print("You are not eligible!")
print("Thank You!")


# In[7]:


high_income = True
good_credit = False
student = True

if (high_income or good_credit) and not student:
    print("You are eligible!")
else:
    print("You are not eligible!")
print("Thank You!")


# In[8]:


high_income = True
good_credit = False
student = True

if (high_income or good_credit) and student:
    print("You are eligible!")
else:
    print("You are not eligible!")
print("Thank You!")


# In[ ]:




