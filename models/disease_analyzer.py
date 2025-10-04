# disease_analyzer.py - Disease analysis functions

import pandas as pd
from efficient_apriori import apriori

def analyze_by_disease(df, target_diseases=None):
    """
    Analyze association rules for specific diseases
    """
    if target_diseases is None:
        target_diseases = df['disease'].unique()
    elif not target_diseases:
        target_diseases = df['disease'].unique()
    elif isinstance(target_diseases, str):
        target_diseases = [target_diseases]
    
    available_diseases = df['disease'].unique()
    valid_diseases = [disease for disease in target_diseases if disease in available_diseases]
    
    if not valid_diseases:
        print("No valid diseases found in the dataset. Available diseases:")
        print(list(available_diseases))
        return {}
    
    results = {}

    for disease in valid_diseases:
        print(f"\n{'='*60}")
        print(f"ANALYZING: {disease.upper()}")
        print(f"{'='*60}")

        disease_data = df[df['disease'] == disease]
        transactions = []

        for _, row in disease_data.iterrows():
            transaction = []
            for symptom in df.columns[1:]:
                if row[symptom] == 1:
                    transaction.append(symptom)
            transactions.append(transaction)

        if len(transactions) < 2:
            print(f"Not enough data for {disease} (only {len(transactions)} transactions)")
            continue

        itemsets, rules = apriori(
            transactions,
            min_support=0.3,
            min_confidence=0.7,
            max_length=4,
            verbosity=0
        )

        results[disease] = {
            'transactions': len(transactions),
            'itemsets': itemsets,
            'rules': rules
        }

        print(f"Transactions: {len(transactions)}")
        print(f"Frequent itemsets: {sum(len(itemsets[size]) for size in itemsets)}")
        print(f"Association rules: {len(rules)}")

        if rules:
            top_rules = sorted(rules, key=lambda x: x.confidence, reverse=True)[:5]
            print("\nTop 5 rules (by confidence):")
            for i, rule in enumerate(top_rules, 1):
                print(f"  {i}. IF {set(rule.lhs)} THEN {set(rule.rhs)} "
                      f"(conf: {rule.confidence:.3f}, supp: {rule.support:.3f})")
        else:
            print("\nNo association rules found for this disease with current parameters.")

    return results

def find_common_symptoms_across_diseases(df):
    """
    Find symptoms that commonly occur across multiple diseases
    """
    symptom_freq = {}
    for symptom in df.columns[1:]:
        freq = df[symptom].mean()
        symptom_freq[symptom] = freq

    print("\n" + "="*60)
    print("MOST COMMON SYMPTOMS ACROSS ALL DISEASES")
    print("="*60)

    sorted_symptoms = sorted(symptom_freq.items(), key=lambda x: x[1], reverse=True)
    for symptom, freq in sorted_symptoms[:10]:
        print(f"  {symptom}: {freq:.3f} ({freq*100:.1f}% of all records)")

def analyze_disease_prevalence(df):
    """
    Analyze how common each disease is in the dataset
    """
    print("\n" + "="*60)
    print("DISEASE PREVALENCE IN DATASET")
    print("="*60)
    
    disease_counts = df['disease'].value_counts()
    total_records = len(df)
    
    for disease, count in disease_counts.items():
        percentage = (count / total_records) * 100
        print(f"  {disease}: {count} records ({percentage:.1f}%)")

def overall_pattern_analysis(df):
    """
    Run overall pattern analysis on the entire dataset
    """
    print("\n" + "="*80)
    print("OVERALL DISEASE SYMPTOM PATTERN ANALYSIS")
    print("="*80)
    
    # Convert dataset to transaction format
    transactions = []
    for _, row in df.iterrows():
        transaction = []
        for symptom in df.columns[1:]:
            if row[symptom] == 1:
                transaction.append(symptom)
        transactions.append(transaction)
    
    print(f"Total transactions: {len(transactions)}")
    print(f"Total diseases: {len(df['disease'].unique())}")
    print(f"Total symptoms: {len(df.columns) - 1}")
    
    # Run Apriori algorithm
    itemsets, rules = apriori(
        transactions,
        min_support=0.15,
        min_confidence=0.6,
        max_length=4,
        verbosity=1
    )
    
    print(f"\nFrequent itemsets found: {sum(len(itemsets[size]) for size in itemsets)}")
    print(f"Association rules found: {len(rules)}")
    
    # Print top rules
    if rules:
        print("\nTop 10 association rules (by confidence):")
        top_rules = sorted(rules, key=lambda x: x.confidence, reverse=True)[:10]
        for i, rule in enumerate(top_rules, 1):
            print(f"  {i}. IF {set(rule.lhs)} THEN {set(rule.rhs)} "
                  f"(conf: {rule.confidence:.3f}, supp: {rule.support:.3f}, lift: {rule.lift:.3f})")
    
    return itemsets, rules

def interactive_disease_analysis(df):
    """
    Interactive function to let user choose which diseases to analyze
    """
    print("\n" + "="*60)
    print("INTERACTIVE DISEASE ANALYSIS")
    print("="*60)
    
    available_diseases = sorted(df['disease'].unique())
    print("Available diseases in dataset:")
    for i, disease in enumerate(available_diseases, 1):
        count = len(df[df['disease'] == disease])
        print(f"  {i}. {disease} ({count} records)")
    
    while True:
        print("\nOptions:")
        print("  1. Analyze specific diseases (enter disease names separated by commas)")
        print("  2. Analyze all diseases")
        print("  3. Analyze top N most common diseases")
        print("  4. Exit interactive analysis")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            diseases_input = input("Enter disease names (separated by commas): ").strip()
            if diseases_input:
                target_diseases = [d.strip() for d in diseases_input.split(',')]
                analyze_by_disease(df, target_diseases)
        
        elif choice == '2':
            analyze_by_disease(df)
        
        elif choice == '3':
            try:
                n = int(input("Enter number of top diseases to analyze: "))
                top_diseases = df['disease'].value_counts().head(n).index.tolist()
                analyze_by_disease(df, top_diseases)
            except ValueError:
                print("Please enter a valid number.")
        
        elif choice == '4':
            break
        
        else:
            print("Invalid choice. Please enter 1-4.")