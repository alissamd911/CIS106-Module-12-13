#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:57:10 2026

@author: alissadinsmore
"""

# Function that loops through the list sequentially and prints each student name
def display_names(names_array):
    print("\n--- Displaying Names ---")
    # Loop through every element in the array from index 0 to the end
    for name in names_array:
        print(name)
        
# Function that iterates backward through the list to print names in reverse order
def display_names_reverse(names_array):
    print("\n--- Displaying Names in Reverse ---")
    # Start at the last index (len - 1), 
    # stop before index -1, and step backward by -1 each iteration
    for i in range(len(names_array) - 1, -1, -1):
        print(names_array[i])

# Main execution 
if __name__ == "__main__":
    # Initialize an array (list) containing exactly 10 student last names 
    students = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
    
    # Execute the forward display function 
    display_names(students)
    
    # Execute the reverse display function 
    display_names_reverse(students)