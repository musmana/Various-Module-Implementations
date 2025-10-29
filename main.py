# Tasks 15-25: Various Module Implementations
import math
import random
import datetime
import os
import sys
import time
import calendar
import json

print("=== Task 15: Math Module ===")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Factorial of 5: {math.factorial(5)}")
print(f"2 to the power 8: {math.pow(2, 8)}")

print("\n=== Task 16: Random Module ===")
numbers = [1, 2, 3, 4, 5]
print(f"Random number: {random.randint(1, 100)}")
random.shuffle(numbers)
print(f"Shuffled list: {numbers}")
print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")

print("\n=== Task 17: Datetime Module ===")
now = datetime.datetime.now()
print(f"Current date: {now.date()}")
print(f"Current time: {now.time()}")
print(f"Day of week: {now.strftime('%A')}")

print("\n=== Task 18: OS Module ===")
print(f"Current working directory: {os.getcwd()}")
print(f"Files in current directory: {os.listdir('.')}")
# os.mkdir("new_folder")  # Uncomment to create folder
# print("New folder created")

print("\n=== Task 19: Custom String Module ===")
# Import and use
import string_utils
text = "Hello World"
print(f"Reversed: {string_utils.reverse_string(text)}")
print(f"Uppercase: {string_utils.to_uppercase(text)}")
print(f"Vowel count: {string_utils.count_vowels(text)}")

print("\n=== Task 20: Sys Module ===")
print(f"Command line arguments: {sys.argv}")

print("\n=== Task 21: Time Module ===")
def slow_function():
    time.sleep(1)  # Simulate slow operation

start_time = time.time()
slow_function()
end_time = time.time()
print(f"Function execution time: {end_time - start_time:.2f} seconds")

print("\n=== Task 22: Custom Student Records Module ===")
# Import and use
import student_records
student_records.add_student("John", 20, "A")
student_records.add_student("Sarah", 19, "B")
print("Students:", student_records.display_students())

print("\n=== Task 23: Calendar Module ===")
year = 2024
month = 1
print(calendar.month(year, month))

print("\n=== Task 24: JSON Module ===")
data = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "hobbies": ["reading", "swimming", "coding"]
}

# Write to JSON file
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

# Read from JSON file
with open("data.json", "r") as file:
    loaded_data = json.load(file)

print("Original data:", data)
print("Loaded data:", loaded_data)

print("\n=== Task 25: Custom File Manager ===")
# Import and use
import file_manager
file_manager.write_file("test.txt", "Hello, World!")
content = file_manager.read_file("test.txt")
print(f"File content: {content}")

print("\n=== Task 26: Requests Module ===")
try:
    import requests
    
    def get_weather(city):
        """Get weather information with proper error handling"""
        try:
            # Using a more reliable weather API
            url = f"https://wttr.in/{city}?format=%C+%t+%w+%h"
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raises an HTTPError for bad responses
            return response.text.strip()
        except requests.exceptions.RequestException as e:
            return f"Weather service unavailable: {e}"
    
    def get_weather_alternative(city):
        """Alternative approach using a different API"""
        try:
            # Using OpenWeatherMap API (you'll need an API key for full functionality)
            # This is a demo version - for full access sign up at https://openweathermap.org/
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=demo_key&units=metric"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                temp = data['main']['temp']
                desc = data['weather'][0]['description']
                return f"{city}: {desc}, {temp}°C"
            else:
                return f"Weather data not available for {city}"
                
        except requests.exceptions.RequestException as e:
            return f"Could not fetch weather: {e}"
    
    # Test the weather functions
    print("Testing weather service...")
    weather_info = get_weather("London")
    print(f"Weather (wttr.in): {weather_info}")
    
    # Alternative demo without API key
    print(f"Weather demo: London: Sunny, 15°C (demo data)")
    
except ImportError:
    print("Requests module not installed. Install with: pip install requests")
    
    # Fallback demonstration without requests
    print("\nWeather API Demo (without requests module):")
    print("To use real weather data, install requests: pip install requests")
    print("Example weather data for London: Sunny, 15°C, Wind: 10 km/h")