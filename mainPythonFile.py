from sys import path
path.append('packages//extraFile.zip')

'''import extra.iota

print(extra.iota.funI())

from extra.iota import funI, fun2

print(funI())
print(fun2())

import extra.good.best.sigma
from extra.good.best.tau import funT
print(extra.good.best.sigma.funS())
print(funT())'''

import extra.good.best.sigma as sig
import extra.good.alpha as alp
from extra.iota import funI
from extra.good.best.beta import funB
print(sig.funS())
print(alp.funA())
print(funI())
print(funB())