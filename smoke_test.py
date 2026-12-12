import torch
from __init__ import MotionHandoff
x=torch.arange(12)[:,None,None,None].expand(-1,2,2,3)
anchor,ctx,start,last=MotionHandoff().extract(x,6,10,9)
assert (start,last)==(6,9) and torch.equal(ctx[:,0,0,0],torch.arange(6,10))
assert torch.equal(anchor,ctx[-1:])
try: MotionHandoff().extract(x,9,10,9)
except ValueError: pass
else: raise AssertionError("one frame accepted")
