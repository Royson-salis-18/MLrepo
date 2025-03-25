import csv

# Function to check if one hypothesis is more general than another
def is_more_general(h1, h2):
    return all(x == "?" or x == y for x, y in zip(h1, h2))

# Candidate-Elimination Algorithm
def candidate_elimination(training_data):
    num_attributes = len(training_data[0]) - 1  # Exclude the label column
    
    # Initialize S and G
    S = None  # Specific Hypothesis - Initially undefined
    G = [["?"] * num_attributes]  # Most General Hypothesis
    
    iteration = 0
    print("\n--- Candidate-Elimination Algorithm Execution ---\n")
    
    for example in training_data:
        attributes = example[:-1]  # Feature values
        label = example[-1]  # Class label
        
        print(f"\nIteration {iteration + 1} - Training Example: {example} (Label: {label})")

        if label == "Yes":  # Positive example
            if S is None:  
                S = attributes[:]  # Initialize S with first positive example
            else:
                for i in range(num_attributes):
                    if S[i] != attributes[i]:
                        S[i] = "?"  # Generalize S
            
            # Remove inconsistent hypotheses from G
            G = [g for g in G if is_more_general(g, S)]

        elif label == "No":  # Negative example
            new_G = []
            for g in G:
                for i in range(num_attributes):
                    if g[i] == "?":  # Specialize hypothesis only where needed
                        if S[i] != attributes[i]:
                            new_hypothesis = g[:]
                            new_hypothesis[i] = S[i]
                            if new_hypothesis not in new_G:  # Avoid duplicates
                                new_G.append(new_hypothesis)

            G = new_G

        # Print hypothesis at each iteration
        print("Specific Hypothesis (S):", S)
        print("General Hypothesis (G):", G)

        iteration += 1

    return S, G

# Load dataset from CSV file
def load_dataset(filename):
    with open(filename, "r") as file:
        reader = csv.reader(file)
        data = [row for row in reader]
    return data[1:]  # Exclude header row

# Sample dataset for testing (replace with actual CSV data)
training_data = [
    ["Sunny", "Warm", "Normal", "Strong", "Warm", "Same", "Yes"],
    ["Sunny", "Warm", "High", "Strong", "Warm", "Same", "Yes"],
    ["Rainy", "Cold", "High", "Strong", "Warm", "Change", "No"],
    ["Sunny", "Warm", "High", "Strong", "Cool", "Change", "Yes"]
]

# Apply Candidate-Elimination Algorithm
S_final, G_final = candidate_elimination(training_data)

# Print final version space
print("\n--- Final Version Space ---")
print("Final Specific Hypothesis (S):", S_final)
print("Final General Hypothesis (G):", G_final)
