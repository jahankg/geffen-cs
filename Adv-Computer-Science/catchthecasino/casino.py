from hmmlearn import hmm
import numpy as np
import matplotlib.pyplot as plt

dice_observations = [[1,0,1,2,3,4,0,2,3,4,3,1,1,3,0,2,3,4,5,2,5,0,5,5,5,4,5,3,5,2,5,5,5]]

model1 = hmm.CategoricalHMM(n_components=2, random_state=99)

initial_distribution = [0.5, 0.5]
model1.startprob_ = initial_distribution

transition_distribution = [[0.95, 0.05],[0.00, 1.00]]
model1.transmat_ = transition_distribution

observation_prob_matrix = [[1/6,1/6,1/6,1/6,1/6,1/6],[0.1,0.1,0.1,0.1,0.1,0.5]]
model1.emissionprob_ = observation_prob_matrix

provided_states = model1.predict(dice_observations)

for i in range(len(provided_states)): 
    if provided_states[i] == 1:
        print("Fake die appeared at roll", i+1)
        break