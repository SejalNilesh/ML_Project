# main.py - Main application and menu system

import pandas as pd
from disease_analyzer import (
    analyze_by_disease, 
    find_common_symptoms_across_diseases, 
    analyze_disease_prevalence, 
    overall_pattern_analysis,
    interactive_disease_analysis
)
from symptom_predictor import (
    interactive_symptom_checker, 
    build_disease_symptom_profiles
)
from apriori_algorithm import test_apriori_manual
from utils import load_dataset, display_dataset_info

def main():
    """
    Main function to run the disease analysis system
    """
    file_path = "synthetic_disease_dataset.csv"
    
    # Load dataset
    df = load_dataset(file_path)
    if df is None:
        return
    
    # Display basic info
    display_dataset_info(df)
    analyze_disease_prevalence(df)
    
    while True:
        print("\n" + "="*80)
        print("MAIN MENU - DISEASE SYMPTOM ANALYSIS & PREDICTION")
        print("="*80)
        print("1. Run overall pattern analysis")
        print("2. Analyze specific diseases")
        print("3. Interactive disease analysis")
        print("4. Find common symptoms across all diseases")
        print("5. Test Apriori algorithm (manual implementation)")
        print("6. Disease prediction from symptoms")
        print("7. View disease-symptom profiles")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            overall_pattern_analysis(df)
        
        elif choice == '2':
            diseases_input = input("Enter disease names to analyze (separated by commas, or press Enter for all): ").strip()
            if diseases_input:
                target_diseases = [d.strip() for d in diseases_input.split(',')]
                analyze_by_disease(df, target_diseases)
            else:
                analyze_by_disease(df)
        
        elif choice == '3':
            interactive_disease_analysis(df)
        
        elif choice == '4':
            find_common_symptoms_across_diseases(df)
        
        elif choice == '5':
            test_apriori_manual()
        
        elif choice == '6':
            interactive_symptom_checker(df)
        
        elif choice == '7':
            build_disease_symptom_profiles(df)
        
        elif choice == '8':
            print("Exiting... Thank you for using the Disease Analysis System!")
            break
        
        else:
            print("Invalid choice. Please enter 1-8.")

if __name__ == "__main__":
    main()