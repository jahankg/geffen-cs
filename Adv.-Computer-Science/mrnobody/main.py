from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

bayes = DiscreteBayesianNetwork()

bayes.add_nodes_from([
    "rain",
    "accident",
    "trainlate",
    "worldcup",
    "coffeeshopclosed",
    "receptionbad",
    "meetsdoctor",
    "doctorsingle",
    "namedmadile"
])

rain = TabularCPD("rain", 3, [[0.70],[0.20],[0.10]], state_names={"rain":["none","light","heavy"]})
accident = TabularCPD("accident", 2, [[0.995],[0.005]], state_names={"accident":["no","yes"]})
trainlate = TabularCPD("trainlate", 2, [[0.80],[0.20]], state_names={"trainlate":["no","yes"]})
worldcup = TabularCPD("worldcup", 2, [[0.97],[0.03]], state_names={"worldcup":["no","yes"]})
coffeeshopclosed = TabularCPD("coffeeshopclosed", 2, [[0.80],[0.20]], state_names={"coffeeshopclosed":["no","yes"]})
receptionbad = TabularCPD("receptionbad", 2, [[0.98],[0.02]], state_names={"receptionbad":["no","yes"]})
meetsdoctor = TabularCPD("meetsdoctor", 2, [[0.90],[0.10]], state_names={"meetsdoctor":["no","yes"]})
doctorsingle = TabularCPD("doctorsingle", 2, [[0.39],[0.61]], state_names={"doctorsingle":["no","yes"]})
namedmadile = TabularCPD("namedmadile", 2, [[0.99],[0.01]], state_names={"namedmadile":["no","yes"]})

bayes.add_cpds(
    rain,
    accident,
    trainlate,
    worldcup,
    coffeeshopclosed,
    receptionbad,
    meetsdoctor,
    doctorsingle,
    namedmadile
)

print(bayes.get_state_probability({
    "rain":"heavy",
    "accident":"yes",
    "trainlate":"yes",
    "worldcup":"yes",
    "coffeeshopclosed":"yes",
    "receptionbad":"yes",
    "meetsdoctor":"yes",
    "doctorsingle":"yes",
    "namedmadile":"yes"
}))