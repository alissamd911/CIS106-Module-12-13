#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:57:40 2026

@author: alissadinsmore
"""

# Function that displays names and corresponding exam scores side by side
def display_parallel(names_array, scores_array):
    print("\n--- Student Exam Scores ---")
    # Loop: Iterate through the indices of the arrays to print matching elements
    for i in range(len(names_array)):
        # Prints the name from index 'i' paired with the score from index 'i' 
        print(f"{names_array[i]}: {scores_array[i]}")

# Function that displays names and scores side by side in reverse order.
def display_parallel_reverse(names_array, scores_array):
    print("\n--- Student Exam Scores (Reverse) ---")
    # Steps backward from the final index down to 0 
    for i in range(len(names_array) - 1, -1, -1):
        print(f"{names_array[i]}: {scores_array[i]}")

# Main execution
if __name__ == "__main__":
    # Array 1: 10 student last names 
    students = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
    
    # Array 2: Parallel array containing the exam scores for each student 
    scores = [85, 92, 78, 64, 95, 88, 71, 83, 90, 76]
    
    # Call both parallel display operations
    display_parallel(students, scores)
    display_parallel_reverse(students, scores)