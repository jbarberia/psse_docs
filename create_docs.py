from contextlib import redirect_stdout
import psse34
import psspy
import pssarrays
import sliderPy
import dyntools
import pssras
import psspihist

modules = [
    psspy,
    pssarrays,
    sliderPy,
    dyntools,
    pssras,
    psspihist,
]

for module in modules:
    print("creating docs for {}".format(module.__name__))
    with open(module.__name__ + ".txt", 'w') as file:
        with redirect_stdout(file):
            help(module)
