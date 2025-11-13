#!/usr/bin/env python
# coding: utf-8

# #### 1. Takes an integer input from the user at runtime, and simply prints True if that number is prime (e.g., 5, 17) or False if it's a composite number or 1 (e.g., 4, 9, 1).
# 
# #### 2. After that its sort the value

# In[45]:


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

n = int(input())
print(is_prime(n))


# #### 1. First prints list2 as empty set  after it takes data from list1 and append  to list2 showing the even numbers in the order they were found. 
# #### 2. Then, it sorts list2 in ascending order and prints the final sorted list.

# In[11]:


list1 = [12, 3, 6, 17, 8, 19, 2]
list2 = []
for i in list1:
    if i % 2 == 0:
        list2.append(i)
print("Before sorting :",list2)
list2.sort()
print("After Sorting",list2)


# In[ ]:





# In[12]:


strings = input().split()
t = tuple(strings)
s = set(t)
result = sorted(s)
print(result)


# #### 1. code iterates through a list of words and, for each word, it counts the total number of vowels (a, e, i, o, u) present in it. It makes sure to check for both uppercase and lowercase vowels.
# 
# #### 2. The final output is a dictionary called vowel_count. This dictionary maps each word from the original list to its corresponding total vowel count

# In[13]:


words = ["apple", "banana", "grape", "cherry", "kiwi"]

vowels = "aeiou"
vowel_count = {}

for word in words:
    count = 0
    for letter in word:
        if letter.lower() in vowels:
            count += 1
    vowel_count[word] = count

print(vowel_count)


# #### 1. first creates a 5x5 matrix named matrix using NumPy. This matrix is filled sequentially with numbers from 1 to 25. The code then prints this matrix
# #### 2. it extracts the main diagonal elements from the matrix using np.diag(). Finally, it calculates and prints the total sum of these extracted diagonal elements

# In[18]:


import numpy as np


# In[19]:


matrix = np.arange(1, 26).reshape(5, 5)
print("Matrix:\n", matrix)


# In[20]:


diagonal = np.diag(matrix)
print("\nDiagonal elements:", diagonal)


# In[21]:


summ = np.sum(diagonal)
print("\nSum of diagonal elements:", summ)


# #### 1. code takes a list of Celsius temperatures and converts it into a Pandas Series called celsius_series. It prints this original series first
# #### 2. it then applies the Celsius to Fahrenheit formula $F = C \times 9/5 + 32$ to the entire series at once.

# In[40]:


import pandas as pd
import matplotlib.pyplot as plt


# In[23]:


temp = [0, 12, 25, 37, 100]


# In[24]:


cel = pd.Series(temp)
print("Celsius Series:\n", cel)


# In[25]:


fah = cel * 9/5 + 32


# In[27]:


temp_df = pd.DataFrame({
    "Celsius": cel,
    "Fahrenheit": fah
})


# In[30]:


print("\nCombined DataFrame:\n", temp_df)


# #### 1. first creates a Pandas DataFrame named df using sample employee data, which includes Name, Department, and Salary columns. It prints the entire DataFrame to show the data
# #### 2. the Salary column and uses the .quantile(0.75) function to calculate the 75th percentile salary. This final calculated value is then printed, telling you the salary level that 75% of employees

# In[31]:


data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace"],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "Finance", "IT"],
    "Salary": [50000, 60000, 55000, 70000, 48000, 65000, 72000]
}


# In[32]:


df = pd.DataFrame(data)
print("Employee DataFrame:\n", df)


# In[33]:


sal = df["Salary"].quantile(0.75)
print( sal)


# In[34]:


high = df[df["Salary"] > sal]
print("Salary abive the 75% quartile :", high)


# #### 1. first creates a Pandas DataFrame with sales records. It then groups the data by Product and calculates the total sales amount for each product type
# #### 2. calculating the total sales per product, the code immediately uses Matplotlib to generate a clear bar chart. This chart visually represents the total sales, making it easy to see

# In[38]:


data = {
    "Product": ["Laptop", "Phone", "Laptop", "Tablet", "Phone", "Tablet", "Laptop"],
    "Category": ["Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics", "Electronics"],
    "Sales": [1000, 500, 1200, 800, 700, 900, 1100]
}

df = pd.DataFrame(data)
df


# In[39]:


total_sales = df.groupby("Product")["Sales"].sum()
print("Total Sales per Product:", total_sales)


# In[41]:


total_sales.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title("Total Sales per Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)  
plt.show()


# #### 1.created a parent class Vehicle with basic attributes like make and model. Then, you've used inheritance to create a child class Car, which borrows these base attributes and adds a new one called num_doors
# #### 2. Car class uses super().__init__() to properly initialize the inherited attributes from Vehicle. It also has a special method, display_info(), which helps print all the details

# In[42]:


class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
class Car(Vehicle):
    def __init__(self, make, model, num_doors):
        super().__init__(make, model)  
        self.num_doors = num_doors
    def display_info(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Number of doors: {self.num_doors}")
my_car = Car("maruthi", "x8", 4)
my_car.display_info()


# #### 1.we have  BankAccount class where the core __balance is kept private (indicated by the double underscores). This means the balance can only be changed using the controlled deposit and withdraw methods,
# #### 2. deposit only works with positive amounts, and withdraw checks for sufficient balance and positive amounts before allowing any change

# In[44]:


class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance  


    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount}")
        else:
            print("Deposit amount must be positive.")

    
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.__balance -= amount
            print(f"Withdrew: ${amount}")
    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
account.deposit(500)
account.withdraw(2000)
account.withdraw(300)
print("Current Balance:", account.get_balance())


# In[ ]:




