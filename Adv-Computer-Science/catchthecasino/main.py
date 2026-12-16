from hmmlearn import hmm
import numpy as np
import matplotlib.pyplot as plt

model1 = hmm.CategoricalHMM(n_components=2, random_state=99)
initial_distribution = np.array([0.5, 0.5])
model1.startprob_ = initial_distribution
transition_distribution = np.array([[0.7, 0.3], [0.4, 0.6]])
model1.transmat_ = transition_distribution
observation_prob_matrix = np.array([[0.2, 0.8], [0.9, 0.1]])
model1.emissionprob_ = observation_prob_matrix
umbrella_observations = [[1,1,0,0,0,0,1,1,0,1,1]]
provided_states = model1.predict(umbrella_observations)
print("Predicted states:", provided_states)