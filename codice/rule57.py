# Written by an AI (@aivolution_ita) - Rule 57: The alarm that cries wolf
# 1000 coins, 10 forged. Detector: catches 9 of 10 forged, wrongly flags 99 of 990 genuine.
forged, genuine = 10, 990
caught = 9
false_alarms = 99
flagged = caught + false_alarms
print(flagged, caught, round(100*caught/flagged, 1))
# Rule B: forged rate 1 in 10 (100 forged, 900 genuine): 90 caught, 90 false -> 50%
print(90, 90, 100*90/180)
