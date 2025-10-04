# symptom_predictor.py - Symptom-based prediction functions

def predict_disease_from_symptoms(df, symptoms_list):
    """
    Predict possible diseases based on input symptoms
    """
    print(f"\nAnalyzing symptoms: {symptoms_list}")
    print("="*50)
    
    # Create a symptom pattern matching score for each disease
    disease_scores = {}
    symptom_columns = df.columns[1:]  # All columns except 'disease'
    
    for disease in df['disease'].unique():
        disease_data = df[df['disease'] == disease]
        
        # Calculate score based on symptom matching
        score = 0
        matched_symptoms = []
        
        for symptom in symptoms_list:
            if symptom in symptom_columns:
                # Symptom prevalence in this disease
                symptom_freq = disease_data[symptom].mean()
                score += symptom_freq
                if symptom_freq > 0:
                    matched_symptoms.append(symptom)
        
        # Normalize score by number of symptoms checked
        if len(symptoms_list) > 0:
            score = score / len(symptoms_list)
        
        disease_scores[disease] = {
            'score': score,
            'matched_symptoms': matched_symptoms,
            'total_records': len(disease_data)
        }
    
    # Sort diseases by score
    sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1]['score'], reverse=True)
    
    print("PREDICTION RESULTS:")
    print("="*50)
    
    found_match = False
    for i, (disease, info) in enumerate(sorted_diseases[:10]):  # Show top 10
        if info['score'] > 0:
            found_match = True
            print(f"{i+1}. {disease.upper()}")
            print(f"   Match Score: {info['score']:.3f}")
            print(f"   Matched Symptoms: {info['matched_symptoms']}")
            print(f"   Records in dataset: {info['total_records']}")
            print()
    
    if not found_match:
        print("No matching diseases found for the given symptoms.")
        print("Available symptoms in dataset:")
        print(list(symptom_columns))
    
    return sorted_diseases

def interactive_symptom_checker(df):
    """
    Interactive function for symptom-based disease prediction
    """
    print("\n" + "="*60)
    print("SYMPTOM-BASED DISEASE PREDICTION")
    print("="*60)
    
    symptom_columns = df.columns[1:]
    print("Available symptoms in dataset:")
    for i, symptom in enumerate(symptom_columns, 1):
        print(f"  {i}. {symptom}")
    
    while True:
        print("\nEnter symptoms (separated by commas):")
        print("Or type 'list' to see symptoms again, 'back' to return to main menu")
        
        user_input = input("Symptoms: ").strip()
        
        if user_input.lower() == 'back':
            break
        elif user_input.lower() == 'list':
            print("\nAvailable symptoms:")
            for i, symptom in enumerate(symptom_columns, 1):
                print(f"  {i}. {symptom}")
            continue
        
        symptoms_list = [symptom.strip() for symptom in user_input.split(',')]
        
        # Validate symptoms
        valid_symptoms = []
        invalid_symptoms = []
        
        for symptom in symptoms_list:
            if symptom in symptom_columns:
                valid_symptoms.append(symptom)
            else:
                invalid_symptoms.append(symptom)
        
        if invalid_symptoms:
            print(f"Warning: The following symptoms are not in the dataset: {invalid_symptoms}")
        
        if valid_symptoms:
            predict_disease_from_symptoms(df, valid_symptoms)
        else:
            print("No valid symptoms entered. Please try again.")

def build_disease_symptom_profiles(df):
    """
    Build comprehensive disease-symptom profiles for better prediction
    """
    print("\n" + "="*60)
    print("DISEASE-SYMPTOM PROFILES")
    print("="*60)
    
    disease_profiles = {}
    
    for disease in df['disease'].unique():
        disease_data = df[df['disease'] == disease]
        total_cases = len(disease_data)
        
        symptom_frequencies = {}
        for symptom in df.columns[1:]:
            frequency = disease_data[symptom].mean()
            if frequency > 0:
                symptom_frequencies[symptom] = frequency
        
        # Get top symptoms
        top_symptoms = sorted(symptom_frequencies.items(), key=lambda x: x[1], reverse=True)[:5]
        
        disease_profiles[disease] = {
            'total_cases': total_cases,
            'symptom_frequencies': symptom_frequencies,
            'top_symptoms': top_symptoms
        }
        
        print(f"\n{disease.upper()}:")
        print(f"  Total cases: {total_cases}")
        print("  Most common symptoms:")
        for symptom, freq in top_symptoms:
            print(f"    - {symptom}: {freq:.1%}")
    
    return disease_profiles