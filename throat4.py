import scipy.stats as stats

x=3
n=10
p1=stats.binom.pmf(x,n,0.5)
print("3 heads",p1)

p2 = 1-stats.binom.pmf(0,n,0.2)-stats.binom.pmf(1,n,0.2)-stats.binom.pmf(2,n,0.2)
print("more than 2 heads",p2)