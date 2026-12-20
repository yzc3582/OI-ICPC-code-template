import sys
def fullReader():
    inp=sys.stdin.read().split()
    for i in inp:
        yield i
def rd(x:type):
    global __ri_iFR
    try:
        __ri_iFR # type: ignore
    except NameError:
        __ri_iFR=fullReader()
    return x(__ri_iFR.__next__())
    # Caution: StopIteration
def doit():
    pass
for i in range(rd(int)):
    doit()