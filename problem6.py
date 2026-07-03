#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 16:58:37 2026

@author: alissadinsmore
"""

# Function that formats and displays the dictionary data cleanly into two columns 
#          with required alignment headers
def print_batting_averages(players_dict):
    
    # Left-align text column headers using the '<' string formatting flag
    print(f"\n{'Player Name':<15} {'Batting Average':<15}")
    print("-" * 32)
    
    # Proceeds through each key-value pair inside the collection systematically
    for player, avg in players_dict.items():
        # Prints player name string and batting average float in aligned format columns
        print(f"{player:<15} {avg:<15.3f}")
    print()


# Main execution
if __name__ == "__main__":
    
    # An empty dictionary to hold player strings as keys and floats as values
    batting_data = {} 
    
    # Attempts to open and process the raw text file dynamically
    try:
        with open("players.txt", "r") as file:
            
            # Read the data file sequentially line-by-line 
            for line in file:
                
                # Filter out empty spaces or stray blank lines
                if line.strip() and "," in line:
                    
                    # Split string content at the comma delimiter 
                    name, avg_str = line.strip().split(",")
                    
                    # Save name key with a float value convert 
                    batting_data[name] = float(avg_str)
                    
        # Triggers our formatting function once data collection finishes loading
        print_batting_averages(batting_data)
        
    except FileNotFoundError:
        # Executes only if the file string path is incorrect
        print("\n[Error]: Could not locate 'players.txt'!")
        print("Please verify that 'players.txt' is saved in your active project directory.\n")