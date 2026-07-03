#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:57:52 2026

@author: alissadinsmore
"""

# Finds and prints the highest and lowest scores along with the student last names 
def display_high_low(names_array, scores_array):
    
    # For highest: initialize high_var to 0
    high_var = 0       # Tracks highest value found so far 
    high_index = 0     # Track the index/position of the highest score 
    
    # For lowest: initialize low_var to 999 (higher than the highest value)
    low_var = 999      # Tracks lowest value found so far 
    low_index = 0      # Track the index/position of the lowest score 
    
    # Proceeds through the array sequentially until reaching the end
    for i in range(len(scores_array)):
        
        # If the current array value is higher than high_var, update our tracking
        if scores_array[i] > high_var:
            high_var = scores_array[i]  # Set high_var to the array value 
            high_index = i               # Set high_index to the position of the array 
            
        # If the current array value is lower than low_var, update our tracking
        if scores_array[i] < low_var:
            low_var = scores_array[i]   # Set low_var to the new lowest array value 
            low_index = i                # Set low_index to the position of the array 
            
    # Uses the captured parallel index references to cleanly display results.
    print("\n" + "=" * 50)
    print(f"Highest Score: {names_array[high_index]} with a score of {high_var}")
    print(f"Lowest Score:  {names_array[low_index]} with a score of {low_var}")
    print("=" * 50 + "\n")


# Main execution
if __name__ == "__main__":
    
    # Populating 10 items directly into parallel arrays
    # Index positions perfectly align between both structures
    students = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
    scores = [85, 92, 78, 64, 95, 88, 71, 83, 90, 76]
    
    display_high_low(students, scores)