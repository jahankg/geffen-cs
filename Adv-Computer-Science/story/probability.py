from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

traffic_model = DiscreteBayesianNetwork([("Rain", "Accident")])

cpd_rain = TabularCPD(variable="Rain", variable_card=3, values=[[0.7], [0.2], [0.1]], state_names={"Rain": ["None", "Light", "Heavy"]})

cpd_accident = TabularCPD(
    variable="Accident",
    variable_card=2,
    values=[
        [0.4, 0.2, 0.1],
        [0.6, 0.8, 0.9]
    ],
    evidence=["Rain"],
    evidence_card=[3],
    state_names={"Accident": ["No", "Yes"], "Rain": ["None", "Light", "Heavy"]},
)

traffic_model.add_cpds(cpd_rain, cpd_accident)
print(traffic_model.check_model())
print(traffic_model.get_state_probability({"Rain": "Heavy", "Accident": "No"})) 