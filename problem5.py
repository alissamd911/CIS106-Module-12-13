#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:58:27 2026

@author: alissadinsmore
"""

# Function that computes individual student grade averages 
def calculate_averages(student_grades_dict):
    student_averages = [] 
    
    # Process each student and their array of grades 
    for student, grades in student_grades_dict.items():
        total = 0
        #Sum the individual list of grades manually
        for g in grades:
            total += g
        # Compute individual average grade
        avg = total / len(grades)
        # Store individual data packet into our list structure 
        student_averages.append([student, avg])
        
    return student_averages

# Main exection
if __name__ == "__main__":
    # Dictionary with name keys and a list of 3 grades as values 
    student_grades = {
        "Smith": [85, 90, 80],
        "Johnson": [92, 88, 95],
        "Williams": [78, 82, 80],
        "Brown": [64, 70, 68],
        "Jones": [95, 98, 92]
    }
    
    # Process the dictionary through our calculation engine 
    averages_list = calculate_averages(student_grades)
    
    # Print formatted list of student averages 
    print(f"{'Student Name':<15} {'Grade Average':<15}")
    print("-" * 30)
    for row in averages_list:
        print(f"{row[0]:<15} {row[1]:<15.2f}")
    print("\n" + "="*30 + "\n")
    
    # Process separate exam averages for the whole class 
    num_students = len(student_grades)
    exam_totals = [0, 0, 0] # Accumulators for Exam 1, Exam 2, and Exam 3
    
    # Add up columns across the rows of grades
    for grades in student_grades.values():
        exam_totals[0] += grades[0]  # Accumulate Exam 1
        exam_totals[1] += grades[1]  # Accumulate Exam 2
        exam_totals[2] += grades[2]  # Accumulate Exam 3
        
    # Output class exam trends cleanly 
    print("Class Averages Per Exam:")
    print(f"Exam 1 Average: {exam_totals[0] / num_students:.2f}")
    print(f"Exam 2 Average: {exam_totals[1] / num_students:.2f}")
    print(f"Exam 3 Average: {exam_totals[2] / num_students:.2f}")