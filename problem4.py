#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:58:03 2026

@author: alissadinsmore
"""

# Main execution
if __name__ == "__main__":
    # Dictionary mapping string student names to integer grades 
    grade_dict = {
        "Smith": 85, "Johnson": 92, "Williams": 78, "Brown": 64, "Jones": 95,
        "Garcia": 88, "Miller": 71, "Davis": 83, "Rodriguez": 90, "Martinez": 76
    }
    
    # Tracking variables for manual mathematical calculations
    total_score = 0
    count = 0
    
    # Layout headers in a neat two-column structure 
    print(f"{'Student Name':<15} {'Grade':<5}")
    print("-" * 22)
    
    # Iterate through the key-value pairs of the dictionary 
    for student, grade in grade_dict.items():
        # Print student details formatted to match column widths 
        print(f"{student:<15} {grade:<5}")
        
        # Accumulate score totals and tally student count manually
        total_score += grade
        count += 1
        
    # Determine and display the overall class average 
    class_average = total_score / count
    print("-" * 22)
    print(f"Class Average:    {class_average:.2f}")