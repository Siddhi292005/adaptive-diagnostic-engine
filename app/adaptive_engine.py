import math

LR=0.1

def probabcorr(ability, difficulty):
    return 1 / (1 + math.exp(-(ability - difficulty)))

def abilityupdate(ability, difficulty, correct):

    p = probabcorr(ability, difficulty)

    ability = ability + LR * ((1 if correct else 0) - p)

    ability = max(0.1, min(ability, 1.0))

    return ability