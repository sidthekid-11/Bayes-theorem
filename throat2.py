pst = 0.2
pstp = 0.2*0.85
pnstp = 0.8*0.02
pp = pstp +pnstp

ppgst = 0.85

pr = (pst * ppgst)/(pp)
print("Probability of testing person positive with sore throat",round(pr,2))