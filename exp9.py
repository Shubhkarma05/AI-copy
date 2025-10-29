from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# -------------------------------
# Aim: To implement a simple Bayesian Network
# Case study: Rain -> Traffic
# -------------------------------

# Define network structure
model = DiscreteBayesianNetwork([('Rain', 'Traffic')])

# Define CPDs (Conditional Probability Distributions)

# P(Rain)
# 0: No rain, 1: Rain
cpd_rain = TabularCPD(
    variable='Rain',
    variable_card=2,
    values=[[0.8],   # P(Rain=0) = 0.8 (No rain)
            [0.2]]   # P(Rain=1) = 0.2 (Rain)
)

# P(Traffic | Rain)
cpd_traffic = TabularCPD(
    variable='Traffic',
    variable_card=2,
    values=[
        [0.9, 0.4],  # P(Traffic=Light | Rain=0, Rain=1)
        [0.1, 0.6]   # P(Traffic=Heavy | Rain=0, Rain=1)
    ],
    evidence=['Rain'],
    evidence_card=[2]
)

# Add CPDs to model
model.add_cpds(cpd_rain, cpd_traffic)

# Validate model
assert model.check_model()

# Perform inference
inference = VariableElimination(model)

# Query: Probability of traffic given that it is raining
result = inference.query(variables=['Traffic'], evidence={'Rain': 1})

print(result)
