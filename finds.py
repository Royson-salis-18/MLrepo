# Function to implement FIND-S Algorithm
def find_s_algorithm(training_data):
    hypothesis = None  # Initially no hypothesis
    iteration = 0  # Track iterations

    for example in training_data:
        if example[-1] == "Yes":  # Consider only positive examples
            if hypothesis is None:
                hypothesis = example[:-1]  # Initialize with first positive example
            else:
                for i in range(len(hypothesis)):
                    if hypothesis[i] != example[i]:  # Generalize different attributes
                        hypothesis[i] = "?"

            # Print hypothesis at each step
            iteration += 1
            print(f"Iteration {iteration}: {hypothesis}")

    return hypothesis

# Sample dataset (Sky, Temp, Humidity, Wind, Water, Forecast, Play)
training_data = [
    ["Sunny", "Warm", "Normal", "Strong", "Warm", "Same", "Yes"],
    ["Sunny", "Warm", "High", "Strong", "Warm", "Same", "Yes"],
    ["Rainy", "Cold", "High", "Strong", "Warm", "Change", "No"],
    ["Sunny", "Warm", "High", "Strong", "Cool", "Change", "Yes"]
]

# Apply FIND-S Algorithm
final_hypothesis = find_s_algorithm(training_data)

# Print Final Hypothesis
print("\nFinal Most Specific Hypothesis:", final_hypothesis)
